#!/bin/bash

# Script para compilar la app Android
# Uso: ./mobile/scripts/build-android.sh [debug|release]

set -e  # Exit on error

BUILD_TYPE=${1:-debug}
PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
FRONTEND_DIR="$PROJECT_ROOT/frontend"

echo "🤖 Compilando Biblia Inteligente para Android ($BUILD_TYPE)"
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
npx cap sync android

echo "✅ Capacitor synced"

# 3. Build Android
echo ""
echo "🏗️  Paso 3/4: Compilando Android app..."

cd android

if [ "$BUILD_TYPE" = "release" ]; then
    echo "Building RELEASE APK..."
    ./gradlew assembleRelease
    
    APK_PATH="app/build/outputs/apk/release/app-release-unsigned.apk"
    
    if [ -f "$APK_PATH" ]; then
        echo ""
        echo "✅ Release APK generado exitosamente!"
        echo "📍 Ubicación: $PROJECT_ROOT/frontend/android/$APK_PATH"
        echo ""
        echo "⚠️  NOTA: Este APK NO está firmado."
        echo "Para publicar en Play Store, genera un AAB firmado:"
        echo "  cd android && ./gradlew bundleRelease"
    fi
    
elif [ "$BUILD_TYPE" = "debug" ]; then
    echo "Building DEBUG APK..."
    ./gradlew assembleDebug
    
    APK_PATH="app/build/outputs/apk/debug/app-debug.apk"
    
    if [ -f "$APK_PATH" ]; then
        echo ""
        echo "✅ Debug APK generado exitosamente!"
        echo "📍 Ubicación: $PROJECT_ROOT/frontend/android/$APK_PATH"
        echo ""
        echo "Para instalar en dispositivo conectado:"
        echo "  adb install $APK_PATH"
    fi
else
    echo "❌ Error: BUILD_TYPE debe ser 'debug' o 'release'"
    exit 1
fi

# 4. Información adicional
echo ""
echo "=============================================="
echo "✨ Compilación completada"
echo ""
echo "📱 Próximos pasos:"

if [ "$BUILD_TYPE" = "debug" ]; then
    echo "  1. Conecta tu dispositivo Android (con USB debugging)"
    echo "  2. Instala con: adb install $APK_PATH"
    echo "  3. O abre en Android Studio: npx cap open android"
else
    echo "  1. Firma el APK si no lo has hecho"
    echo "  2. O genera AAB para Play Store: ./gradlew bundleRelease"
    echo "  3. Sube a Google Play Console"
fi

echo ""
echo "=============================================="

