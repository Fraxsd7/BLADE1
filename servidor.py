from flask import Flask, jsonify, send_file, Response
from flask_cors import CORS
import pytesseract
import cv2
import base64
import os
import threading
import time
from datetime import datetime

app = Flask(__name__)
CORS(app)

CARPETA_VIDEOS = os.path.expanduser('~/grabaciones')
os.makedirs(CARPETA_VIDEOS, exist_ok=True)

grabacion = {'activa': False, 'writer': None, 'archivo': None, 'cap': None}
lock = threading.Lock()


@app.route('/estado')
def estado():
    return jsonify({"estado": "ok", "version": "2.0"})


@app.route('/foto')
def foto():
    with lock:
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            return jsonify({"error": "Sin cámara", "texto": "", "imagen": ""}), 500
        ret, frame = cap.read()
        cap.release()
        if not ret:
            return jsonify({"error": "Sin imagen", "texto": "", "imagen": ""}), 500

        gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gris = cv2.equalizeHist(gris)
        texto = pytesseract.image_to_string(gris, lang='spa+eng')

        _, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 85])
        imagen_b64 = base64.b64encode(buffer).decode('utf-8')

        return jsonify({"texto": texto.strip(), "imagen": imagen_b64})


@app.route('/stream-frame')
def stream_frame():
    if grabacion['activa'] and grabacion['cap']:
        ret, frame = grabacion['cap'].read()
    else:
        cap = cv2.VideoCapture(0)
        ret, frame = cap.read()
        cap.release()

    if not ret:
        return Response(status=503)

    frame = cv2.resize(frame, (640, 480))
    _, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 70])
    return Response(buffer.tobytes(), mimetype='image/jpeg')


@app.route('/grabar/iniciar')
def grabar_iniciar():
    with lock:
        if grabacion['activa']:
            return jsonify({"error": "Ya grabando"}), 400

        nombre = 'video_' + datetime.now().strftime('%Y%m%d_%H%M%S') + '.avi'
        ruta = os.path.join(CARPETA_VIDEOS, nombre)

        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            return jsonify({"error": "Sin cámara"}), 500

        fourcc = cv2.VideoWriter_fourcc(*'XVID')
        writer = cv2.VideoWriter(ruta, fourcc, 15.0, (640, 480))

        grabacion['activa'] = True
        grabacion['writer'] = writer
        grabacion['archivo'] = nombre
        grabacion['cap'] = cap

        def grabar_frames():
            while grabacion['activa']:
                ret, frame = cap.read()
                if ret:
                    writer.write(cv2.resize(frame, (640, 480)))
                time.sleep(1/15)

        threading.Thread(target=grabar_frames, daemon=True).start()
        return jsonify({"estado": "grabando", "archivo": nombre})


@app.route('/grabar/detener')
def grabar_detener():
    with lock:
        if not grabacion['activa']:
            return jsonify({"error": "No hay grabación"}), 400

        nombre = grabacion['archivo']
        grabacion['activa'] = False
        time.sleep(0.5)

        if grabacion['writer']: grabacion['writer'].release()
        if grabacion['cap']: grabacion['cap'].release()

        grabacion.update({'writer': None, 'cap': None, 'archivo': None})
        return jsonify({"estado": "guardado", "archivo": nombre})


@app.route('/grabaciones/<nombre>')
def descargar(nombre):
    ruta = os.path.join(CARPETA_VIDEOS, nombre)
    if not os.path.exists(ruta):
        return jsonify({"error": "No encontrado"}), 404
    return send_file(ruta, as_attachment=True)


if __name__ == '__main__':
    print("=" * 45)
    print("  Blade 1 Servidor v2.0")
    print("  Puerto: 5000")
    print(f"  Videos: {CARPETA_VIDEOS}")
    print("  Ctrl+C para detener")
    print("=" * 45)
    app.run(host='0.0.0.0', port=5000, debug=False, threaded=True)
