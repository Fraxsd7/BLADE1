# 🕶️ Blade 1 — Guía Completa v2.0

## 📁 Archivos

| Archivo | Qué hace |
|---|---|
| `index.html` | La app del celular (PWA instalable) |
| `manifest.json` | Le dice al celular que es una app real |
| `sw.js` | Hace que funcione sin internet |
| `icons/` | Íconos de la app |
| `servidor.py` | El servidor que corre en la Raspberry |
| `setup.sh` | Configura todo automáticamente (correr una vez) |

---

## 🚀 Configuración inicial (una sola vez)

### 1. Subir archivos a la Raspberry

Desde tu PC (CMD):
```bash
scp servidor.py blade1@Blade1.local:~/servidor.py
scp setup.sh blade1@Blade1.local:~/setup.sh
```

### 2. Correr el script de configuración

En la Raspberry (SSH):
```bash
chmod +x setup.sh
./setup.sh
```

Esto hace todo automáticamente:
- Instala dependencias
- Configura el hotspot WiFi
- Configura el arranque automático del servidor

---

## 📱 Instalar la app en el celular

### Android:
1. Abrí Chrome en el celular
2. Entrá a `http://10.42.0.1:5000` (con hotspot) o `http://192.168.1.37:5000` (con WiFi)

> ⚠️ Necesitás servir el `index.html` desde el servidor Flask. Agregá la ruta `/` al servidor o usá Live Server desde VS Code.

3. Tocá los 3 puntitos → **"Agregar a pantalla de inicio"**
4. ¡Listo! Aparece como app con ícono propio

### iOS (iPhone):
1. Abrí Safari (no Chrome)
2. Entrá a la misma URL
3. Tocá el botón de compartir → **"Agregar a inicio"**

---

## 📡 Cómo conectarse

### En la calle (sin WiFi):
1. Encendé los lentes
2. En el celular: WiFi → conectate a **"Blade1"** (clave: `blade1234`)
3. Abrí la app
4. IP: `10.42.0.1`

### En casa (con WiFi):
1. Conectá la Raspberry al WiFi de tu casa
2. Abrí la app
3. IP: `192.168.1.37` (o la que te dé el router)

---

## 🔧 Funciones de la app

| Botón | Qué hace |
|---|---|
| 📸 Foto + OCR | Saca foto y detecta texto |
| ▶️ Stream | Video en tiempo real |
| 🎥 Grabar | Graba video HD |
| 🌐 Traducir | Traduce el texto detectado |
| 🔊 Leer | Lee el texto en voz alta |
| 🔄 Limpiar | Borra todo |

### Opciones automáticas (en Config):
- **Leer automáticamente** → apenas detecta texto, lo lee solo
- **Traducir automáticamente** → apenas detecta texto, lo traduce solo

---

## ❗ Solución de problemas

| Problema | Solución |
|---|---|
| "Sin conexión" | Verificá IP y que el servidor esté corriendo |
| Stream lento | Bajá los FPS en Configuración |
| OCR impreciso | Mejorá la iluminación, acercate al texto |
| No instala como app | Usá Chrome en Android, Safari en iOS |
| Servidor no arranca | En SSH: `sudo systemctl restart blade1` |

---

## 👥 Equipo

Iván Moreno · Franco García · Benjamín Faustino · Luciano Gómez  
EEST N°3 Carlos Acuña — Prácticas Profesionales 2025
