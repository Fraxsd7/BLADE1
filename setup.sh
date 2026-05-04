#!/bin/bash
# ══════════════════════════════════════════════════════════════
# setup.sh — Configuración automática Blade 1
# Corre este script UNA SOLA VEZ en la Raspberry.
# Después todo funciona solo al encender.
#
# CÓMO CORRERLO:
#   chmod +x setup.sh
#   ./setup.sh
# ══════════════════════════════════════════════════════════════

echo ""
echo "╔══════════════════════════════════╗"
echo "║   Blade 1 — Configuración v2.0   ║"
echo "╚══════════════════════════════════╝"
echo ""

# ── PASO 1: Instalar dependencias ──
echo ">>> Instalando dependencias..."
pip install flask flask-cors opencv-python pytesseract --break-system-packages -q
sudo apt install tesseract-ocr tesseract-ocr-spa -y -q
echo "✅ Dependencias instaladas"

# ── PASO 2: Crear carpeta de grabaciones ──
mkdir -p ~/grabaciones
echo "✅ Carpeta de grabaciones creada"

# ── PASO 3: Copiar servidor al lugar correcto ──
cp servidor.py ~/servidor.py
echo "✅ Servidor copiado"

# ── PASO 4: Configurar hotspot automático ──
echo ">>> Configurando hotspot..."

# Crea la red WiFi "Blade1" con contraseña "blade1234"
sudo nmcli device wifi hotspot \
  ssid "Blade1" \
  password "blade1234" \
  ifname wlan0 2>/dev/null || true

# Hace que el hotspot arranque solo si no hay WiFi disponible
sudo nmcli connection modify Hotspot \
  connection.autoconnect yes \
  connection.autoconnect-priority -10 2>/dev/null || true

echo "✅ Hotspot configurado (red: Blade1, clave: blade1234)"

# ── PASO 5: Crear servicio que arranca el servidor solo ──
echo ">>> Configurando arranque automático..."

# Crea un servicio de systemd
sudo tee /etc/systemd/system/blade1.service > /dev/null << 'EOF'
[Unit]
Description=Blade 1 Servidor
After=network.target

[Service]
Type=simple
User=blade1
WorkingDirectory=/home/blade1
ExecStart=/usr/bin/python3 /home/blade1/servidor.py
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
EOF

# Activa el servicio para que arranque con el sistema
sudo systemctl daemon-reload
sudo systemctl enable blade1.service
sudo systemctl start blade1.service

echo "✅ Servidor configurado para arrancar automáticamente"

# ── RESUMEN FINAL ──
echo ""
echo "╔══════════════════════════════════════════════╗"
echo "║           CONFIGURACIÓN COMPLETA             ║"
echo "╠══════════════════════════════════════════════╣"
echo "║ Red WiFi:     Blade1                         ║"
echo "║ Contraseña:   blade1234                      ║"
echo "║ IP hotspot:   10.42.0.1                      ║"
echo "║ Puerto:       5000                           ║"
echo "╠══════════════════════════════════════════════╣"
echo "║ Desde ahora, al encender la Raspberry:       ║"
echo "║ 1. El servidor arranca solo                  ║"
echo "║ 2. Si hay WiFi conocido → se conecta         ║"
echo "║ 3. Si no hay WiFi → activa el hotspot        ║"
echo "╚══════════════════════════════════════════════╝"
echo ""
