#!/bin/bash

# Script para compilar la app iOS
# Uso: ./mobile/scripts/build-ios.sh [simulator|device]

set -e  # Exit on error

BUILD_TARGET=${1:-simulator}
PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
FRONTEND_DIR="$PROJECT_ROOT/frontend"

# Verificar que estamos en macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "❌ Error: iOS solo se puede compilar en macOS"
    exit 1
fi

echo "🍎 Compilando Biblia Inteligente para iOS ($BUILD_TARGET)"
echo "=============================================="

# Verificar que estamos en el directorio correcto
if [ ! -d "$FRONTEND_DIR" ]; then
    echo "❌ Error: No se encuentra el directorio frontend"
    exit 1
fi

cd "$FRONTEND_DIR"

# 1. Build de la web app
echo ""
echo "📦 Paso 1/4: Building web app..."
npm run build

if [ ! -d "dist" ]; then
    echo "❌ Error: Build falló. No se creó el directorio dist/"
    exit 1
fi

echo "✅ Web app built successfully"

# 2. Sync con Capacitor
echo ""
echo "🔄 Paso 2/4: Sincronizando con Capacitor..."
npx cap sync ios

echo "✅ Capacitor synced"

# 3. Pod install
echo ""
echo "📦 Paso 3/4: Instalando CocoaPods..."
cd ios/App
pod install
cd ../..

echo "✅ Pods installed"

# 4. Build iOS
echo ""
echo "🏗️  Paso 4/4: Compilando iOS app..."

cd ios/App

if [ "$BUILD_TARGET" = "simulator" ]; then
    echo "Building for iOS Simulator..."
    
    xcodebuild -workspace App.xcworkspace \
               -scheme App \
               -configuration Debug \
               -sdk iphonesimulator \
               -derivedDataPath ./build \
               build
    
    echo ""
    echo "✅ iOS Simulator build completado!"
    echo ""
    echo "Para ejecutar en simulador:"
    echo "  npx cap run ios"
    echo "O abre Xcode:"
    echo "  npx cap open ios"
    
elif [ "$BUILD_TARGET" = "device" ]; then
    echo "Building for iOS Device..."
    echo "⚠️  NOTA: Requiere certificados de desarrollador configurados"
    echo ""
    
    # Verificar que Xcode está instalado
    if ! command -v xcodebuild &> /dev/null; then
        echo "❌ Error: Xcode no está instalado"
        exit 1
    fi
    
    echo "Abriendo proyecto en Xcode..."
    echo "Por favor completa el build en Xcode:"
    echo "  1. Selecciona tu Team en Signing & Capabilities"
    echo "  2. Conecta tu iPhone"
    echo "  3. Product > Build (Cmd+B)"
    echo "  4. Product > Run (Cmd+R)"
    
    open App.xcworkspace
    
else
    echo "❌ Error: BUILD_TARGET debe ser 'simulator' o 'device'"
    exit 1
fi

echo ""
echo "=============================================="
echo "✨ Proceso completado"
echo ""

if [ "$BUILD_TARGET" = "simulator" ]; then
    echo "📱 Próximos pasos:"
    echo "  1. Lista simuladores: xcrun simctl list devices"
    echo "  2. Ejecuta en simulador: npx cap run ios"
    echo "  3. O usa Xcode para más opciones"
fi

echo ""
echo "=============================================="

