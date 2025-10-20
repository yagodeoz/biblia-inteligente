#!/bin/bash

# Script de setup inicial para desarrollo móvil
# Uso: ./mobile/scripts/setup-mobile.sh

set -e

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
FRONTEND_DIR="$PROJECT_ROOT/frontend"

echo "📱 Setup de Desarrollo Móvil - Biblia Inteligente"
echo "=============================================="
echo ""

cd "$FRONTEND_DIR"

# 1. Instalar dependencias de Capacitor
echo "📦 Paso 1/5: Instalando Capacitor..."
npm install --save @capacitor/core @capacitor/cli
npm install --save @capacitor/android @capacitor/ios

echo "✅ Capacitor instalado"

# 2. Instalar plugins útiles
echo ""
echo "📦 Paso 2/5: Instalando plugins de Capacitor..."
npm install --save @capacitor/splash-screen
npm install --save @capacitor/status-bar
npm install --save @capacitor/network
npm install --save @capacitor/share
npm install --save @capacitor/device

echo "✅ Plugins instalados"

# 3. Verificar que existe capacitor.config.ts
echo ""
echo "🔍 Paso 3/5: Verificando configuración..."

if [ ! -f "capacitor.config.ts" ]; then
    echo "⚠️  capacitor.config.ts no encontrado, creando..."
    npx cap init "Biblia Inteligente" "com.bibliainteligente.app" --web-dir=dist
else
    echo "✅ capacitor.config.ts encontrado"
fi

# 4. Build inicial
echo ""
echo "🏗️  Paso 4/5: Compilando web app..."
npm run build

if [ ! -d "dist" ]; then
    echo "❌ Error: Build falló"
    exit 1
fi

echo "✅ Web app compilada"

# 5. Crear plataformas
echo ""
echo "📱 Paso 5/5: Añadiendo plataformas..."

# Android
if [ ! -d "android" ]; then
    echo "Añadiendo plataforma Android..."
    npx cap add android
    echo "✅ Android añadido"
else
    echo "✅ Android ya existe"
fi

# iOS (solo en macOS)
if [[ "$OSTYPE" == "darwin"* ]]; then
    if [ ! -d "ios" ]; then
        echo "Añadiendo plataforma iOS..."
        npx cap add ios
        
        # Pod install
        echo "Instalando CocoaPods..."
        cd ios/App
        pod install
        cd ../..
        
        echo "✅ iOS añadido"
    else
        echo "✅ iOS ya existe"
    fi
else
    echo "⚠️  Saltando iOS (no estás en macOS)"
fi

# 6. Sync inicial
echo ""
echo "🔄 Sincronizando..."
npx cap sync

echo ""
echo "=============================================="
echo "✨ ¡Setup completado!"
echo ""
echo "📋 Verificación del entorno:"
echo ""

# Verificar herramientas
echo "Node.js: $(node --version)"
echo "NPM: $(npm --version)"

if command -v java &> /dev/null; then
    echo "Java: $(java -version 2>&1 | head -n 1)"
else
    echo "⚠️  Java: No instalado (necesario para Android)"
fi

if command -v xcodebuild &> /dev/null; then
    echo "Xcode: $(xcodebuild -version | head -n 1)"
else
    echo "⚠️  Xcode: No instalado (necesario para iOS en macOS)"
fi

if command -v adb &> /dev/null; then
    echo "ADB: $(adb --version | head -n 1)"
else
    echo "⚠️  ADB: No instalado (útil para Android)"
fi

echo ""
echo "📱 Próximos pasos:"
echo ""
echo "Para Android:"
echo "  ./mobile/scripts/build-android.sh debug"
echo "  npx cap open android"
echo ""

if [[ "$OSTYPE" == "darwin"* ]]; then
    echo "Para iOS:"
    echo "  ./mobile/scripts/build-ios.sh simulator"
    echo "  npx cap open ios"
    echo ""
fi

echo "Consulta mobile/README.md para más detalles"
echo ""
echo "=============================================="

