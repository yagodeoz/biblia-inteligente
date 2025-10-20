# 📱 Compilación de App Móvil - Biblia Inteligente

Esta guía te muestra cómo compilar la aplicación como app nativa para iOS y Android usando Capacitor.

## 📋 Prerrequisitos

### Para Android
- **Android Studio** (última versión)
- **JDK 11** o superior
- **Android SDK** (API 22+)
- **Gradle** (se instala con Android Studio)

### Para iOS (solo en macOS)
- **Xcode** 14+ (desde Mac App Store)
- **CocoaPods** (`sudo gem install cocoapods`)
- **Cuenta de desarrollador Apple** (para deploy)

## 🚀 Instalación Inicial (Una sola vez)

```bash
# Desde la raíz del proyecto
cd frontend

# Instala Capacitor
npm install @capacitor/core @capacitor/cli
npm install @capacitor/android @capacitor/ios

# Instala plugins útiles
npm install @capacitor/splash-screen @capacitor/status-bar @capacitor/network @capacitor/share

# Inicializa Capacitor (ya configurado en capacitor.config.ts)
npx cap init
```

## 📦 Compilación

### 1. Build de la Web App

```bash
cd frontend

# Build de producción
npm run build

# Verifica que se creó dist/
ls -la dist/
```

### 2. Sincronizar con Capacitor

```bash
# Copia el build a las plataformas nativas
npx cap sync
```

## 🤖 Android

### Compilar para Android

```bash
# Método 1: Abrir en Android Studio (recomendado)
npx cap open android

# En Android Studio:
# 1. Build > Generate Signed Bundle / APK
# 2. Selecciona APK o AAB (Android App Bundle)
# 3. Sigue el wizard para firmar la app
```

```bash
# Método 2: Línea de comandos
cd android
./gradlew assembleDebug          # APK debug
./gradlew assembleRelease        # APK release
./gradlew bundleRelease          # AAB para Play Store

# Los archivos se generan en:
# android/app/build/outputs/apk/debug/app-debug.apk
# android/app/build/outputs/apk/release/app-release.apk
# android/app/build/outputs/bundle/release/app-release.aab
```

### Instalar en Dispositivo Android

```bash
# Via USB (activa depuración USB en tu dispositivo)
adb install android/app/build/outputs/apk/debug/app-debug.apk

# O usando Android Studio:
# Run > Run 'app' (Shift+F10)
```

### Emulador Android

```bash
# Lista emuladores disponibles
emulator -list-avds

# Inicia un emulador
emulator -avd Pixel_5_API_30 &

# Ejecuta la app
npx cap run android
```

## 🍎 iOS

### Compilar para iOS

```bash
# Abrir en Xcode
npx cap open ios

# En Xcode:
# 1. Selecciona tu equipo de desarrollo (Signing & Capabilities)
# 2. Conecta tu iPhone o selecciona un simulador
# 3. Product > Archive (para producción)
# 4. Distribute App > App Store Connect (para subir)
```

### Simulador iOS

```bash
# Lista simuladores disponibles
xcrun simctl list devices

# Ejecuta en simulador
npx cap run ios
```

### Build desde línea de comandos

```bash
cd ios/App

# Build para simulador
xcodebuild -workspace App.xcworkspace -scheme App -configuration Debug -sdk iphonesimulator

# Build para dispositivo (requiere certificados)
xcodebuild -workspace App.xcworkspace -scheme App -configuration Release -sdk iphoneos archive -archivePath ./build/App.xcarchive

# Exportar IPA
xcodebuild -exportArchive -archivePath ./build/App.xcarchive -exportPath ./build -exportOptionsPlist exportOptions.plist
```

## 🔄 Workflow de Desarrollo

```bash
# 1. Haz cambios en el código React
vim frontend/src/pages/Home.tsx

# 2. Rebuild
cd frontend
npm run build

# 3. Sincroniza
npx cap sync

# 4. Prueba en dispositivo
npx cap run android
# o
npx cap run ios
```

## 📝 Scripts NPM Útiles

Añade estos scripts a `frontend/package.json`:

```json
{
  "scripts": {
    "mobile:sync": "npm run build && npx cap sync",
    "mobile:android": "npm run mobile:sync && npx cap open android",
    "mobile:ios": "npm run mobile:sync && npx cap open ios",
    "mobile:run:android": "npm run mobile:sync && npx cap run android",
    "mobile:run:ios": "npm run mobile:sync && npx cap run ios"
  }
}
```

Uso:
```bash
npm run mobile:android    # Abre Android Studio
npm run mobile:ios        # Abre Xcode
npm run mobile:run:android # Ejecuta en emulador Android
npm run mobile:run:ios    # Ejecuta en simulador iOS
```

## 🎨 Iconos y Splash Screens

### Generar Recursos

```bash
# Instala herramienta de recursos
npm install -g @capacitor/assets

# Crea estos archivos en frontend/resources/:
# - icon.png (1024x1024px)
# - splash.png (2732x2732px)

# Genera todos los tamaños
npx capacitor-assets generate
```

### Manual

Coloca tus iconos en:
- **Android**: `android/app/src/main/res/` (mipmap-*)
- **iOS**: `ios/App/App/Assets.xcassets/AppIcon.appiconset/`

## 🔐 Firma de Aplicaciones

### Android (Keystore)

```bash
# Genera keystore
keytool -genkey -v -keystore biblia-inteligente.keystore \
  -alias biblia -keyalg RSA -keysize 2048 -validity 10000

# Configura en android/key.properties:
storePassword=tu-password
keyPassword=tu-password
keyAlias=biblia
storeFile=../biblia-inteligente.keystore

# Edita android/app/build.gradle para usar el keystore
```

### iOS (Certificados)

```bash
# Descarga certificados desde Apple Developer Portal
# Configura en Xcode: Signing & Capabilities
# Selecciona tu Team y Profile
```

## 🚀 Publicación

### Google Play Store

1. Genera AAB firmado: `./gradlew bundleRelease`
2. Ve a [Google Play Console](https://play.google.com/console)
3. Crea una nueva app
4. Sube el AAB en "Production" o "Internal testing"
5. Completa el listado de la tienda
6. Envía para revisión

### Apple App Store

1. Archiva en Xcode: Product > Archive
2. Distribute App > App Store Connect
3. Ve a [App Store Connect](https://appstoreconnect.apple.com)
4. Completa la información de la app
5. Añade screenshots (usa simulador)
6. Envía para revisión

## 🐛 Troubleshooting

### Error: "Could not resolve all dependencies"
```bash
cd android
./gradlew clean
./gradlew build --refresh-dependencies
```

### Error: "Pod install failed"
```bash
cd ios/App
pod deintegrate
pod install
```

### App no se conecta al backend
```bash
# Edita frontend/src/hooks/useApi.ts
# Cambia localhost por la IP de tu computadora o API en producción
const API_BASE_URL = 'https://tu-api-en-produccion.com';
```

### Permisos denegados
Añade permisos en:
- **Android**: `android/app/src/main/AndroidManifest.xml`
- **iOS**: `ios/App/App/Info.plist`

## 📊 Tamaños Aproximados

- **APK Debug**: ~15-20 MB
- **APK Release**: ~10-15 MB
- **AAB**: ~8-12 MB
- **iOS IPA**: ~15-20 MB

## 🔄 Actualizar Capacitor

```bash
cd frontend
npm install @capacitor/core@latest @capacitor/cli@latest
npm install @capacitor/android@latest @capacitor/ios@latest
npx cap sync
```

## 📱 Testing

- **Android**: Usa Firebase Test Lab o BrowserStack
- **iOS**: Usa TestFlight para beta testing
- **Ambos**: Considera Appetize.io para testing en navegador

## 💡 Tips

1. **Deep Links**: Configura scheme `bibliainteligente://` para abrir la app desde web
2. **Push Notifications**: Añade Firebase Cloud Messaging
3. **Analytics**: Integra Firebase Analytics o similar
4. **Offline**: Implementa Service Worker para funcionalidad offline
5. **Updates**: Usa Capawesome Live Updates para updates sin resubmit

---

**¿Problemas?** Consulta la [documentación oficial de Capacitor](https://capacitorjs.com/docs)

