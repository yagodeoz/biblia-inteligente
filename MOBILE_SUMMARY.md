# 📱 Resumen de Compilación Móvil

## ✅ Archivos Creados para Móvil

### 📁 Estructura Nueva

```
mobile/
├── README.md                    # Documentación completa
├── MOBILE_QUICK_START.md        # Inicio rápido
├── .gitignore                   # Archivos a ignorar
├── android-manifest.xml         # Plantilla de permisos Android
├── ios-info.plist              # Plantilla de permisos iOS
├── exportOptions.plist         # Config para export iOS
└── scripts/
    ├── setup-mobile.sh         # Setup inicial (1 comando)
    ├── build-android.sh        # Compilar Android
    └── build-ios.sh            # Compilar iOS

frontend/
└── capacitor.config.ts         # Configuración Capacitor
```

## 🚀 Comandos Principales

### Setup (Solo una vez)

```bash
cd frontend
npm run mobile:setup
```

Esto instala:
- ✅ Capacitor core y CLI
- ✅ Plugins nativos (splash, status bar, etc.)
- ✅ Plataformas Android/iOS
- ✅ Dependencias nativas

### Compilación

```bash
# Android
npm run mobile:build:android              # APK debug
npm run mobile:build:android:release      # APK release

# iOS  
npm run mobile:build:ios                  # Simulador

# O abrir en IDE nativo
npm run mobile:android                    # Android Studio
npm run mobile:ios                        # Xcode
```

### Desarrollo

```bash
# Sincronizar cambios
npm run mobile:sync

# Ejecutar en dispositivo/emulador
npm run mobile:run:android
npm run mobile:run:ios
```

## 📱 Outputs Generados

### Android

Después de compilar:

```
frontend/android/app/build/outputs/
├── apk/
│   ├── debug/
│   │   └── app-debug.apk          # Para testing (~15 MB)
│   └── release/
│       └── app-release.apk        # Para distribución (~10 MB)
└── bundle/
    └── release/
        └── app-release.aab        # Para Play Store (~8 MB)
```

### iOS

```
frontend/ios/build/
└── App.xcarchive                   # Archive para App Store
```

## 🛠️ Tecnología Usada

**Capacitor** (de Ionic)
- Convierte la app web React en app nativa
- No requiere reescribir código
- Acceso a APIs nativas
- Soporta plugins
- Build nativo real (no WebView simple)

## 🔧 Scripts Bash Creados

### 1. setup-mobile.sh
- Instala Capacitor y plugins
- Crea plataformas Android/iOS
- Hace build inicial
- Sync automático

### 2. build-android.sh
- Acepta parámetro: `debug` o `release`
- Build de web app
- Sync con Capacitor
- Compilación con Gradle
- Muestra ubicación del APK

### 3. build-ios.sh
- Acepta parámetro: `simulator` o `device`
- Build de web app
- Sync con Capacitor
- Pod install automático
- Compilación con xcodebuild

## 📦 Scripts NPM Añadidos

En `frontend/package.json`:

```json
{
  "scripts": {
    "mobile:setup": "Setup inicial",
    "mobile:sync": "Build + sync",
    "mobile:android": "Abrir Android Studio",
    "mobile:ios": "Abrir Xcode",
    "mobile:run:android": "Ejecutar en Android",
    "mobile:run:ios": "Ejecutar en iOS",
    "mobile:build:android": "APK debug",
    "mobile:build:android:release": "APK release",
    "mobile:build:ios": "Build iOS simulator"
  }
}
```

## 🎨 Personalización

### Cambiar Nombre de App

Edita `frontend/capacitor.config.ts`:
```typescript
appName: 'Tu Nombre'
```

### Cambiar Bundle ID

```typescript
appId: 'com.tuempresa.tuapp'
```

### Iconos y Splash

```bash
# Coloca tus imágenes:
frontend/resources/icon.png (1024x1024)
frontend/resources/splash.png (2732x2732)

# Genera todos los tamaños:
npm install -g @capacitor/assets
npx capacitor-assets generate
```

## 🔐 Firma de Apps

### Android

```bash
# 1. Genera keystore
keytool -genkey -v -keystore biblia.keystore \
  -alias biblia -keyalg RSA -keysize 2048 -validity 10000

# 2. Configura en android/key.properties
storePassword=tu-password
keyPassword=tu-password
keyAlias=biblia
storeFile=../biblia.keystore

# 3. Build firmado
npm run mobile:build:android:release
```

### iOS

1. Configura Team en Xcode (Signing & Capabilities)
2. Product > Archive
3. Distribute App > App Store Connect

## 📊 Tamaños de App

- **Android APK (debug)**: ~15-20 MB
- **Android APK (release)**: ~10-15 MB
- **Android AAB**: ~8-12 MB (recomendado para Play Store)
- **iOS IPA**: ~15-20 MB

## 🚀 Publicación

### Google Play Store

1. `npm run mobile:build:android:release`
2. Ve a [Google Play Console](https://play.google.com/console)
3. Crea nueva app
4. Sube AAB en "Production"
5. Completa listado
6. Envía para revisión

### Apple App Store

1. Archive en Xcode
2. Distribute > App Store Connect
3. Ve a [App Store Connect](https://appstoreconnect.apple.com)
4. Completa información
5. Añade screenshots
6. Envía para revisión

## 🎯 Ventajas de esta Implementación

✅ **Reutiliza código**: Usa la misma app React
✅ **Rápido**: No hay que reescribir nada
✅ **Nativo**: Build nativo real, no solo WebView
✅ **Plugins**: Acceso a APIs nativas cuando se necesite
✅ **Hot Reload**: Desarrollo rápido con live reload
✅ **Un código**: Web, Android e iOS desde la misma base

## 📚 Documentación

- **Guía rápida**: `mobile/MOBILE_QUICK_START.md`
- **Guía completa**: `mobile/README.md`
- **Capacitor Docs**: https://capacitorjs.com
- **Android Docs**: https://developer.android.com
- **iOS Docs**: https://developer.apple.com

## 🐛 Problemas Comunes

### "npx: command not found"
```bash
npm install -g npm@latest
```

### "ANDROID_HOME not set"
```bash
export ANDROID_HOME=$HOME/Library/Android/sdk
export PATH=$PATH:$ANDROID_HOME/platform-tools
```

### "No se encuentra Xcode"
```bash
sudo xcode-select --install
```

### App no conecta al backend
```typescript
// frontend/src/hooks/useApi.ts
const API_BASE_URL = 'https://tu-api-en-produccion.com';
// NO uses 'localhost' en móvil
```

## ✨ Features Móvil Adicionales (Futuro)

- [ ] Push notifications (Firebase)
- [ ] Modo offline con Storage API
- [ ] Compartir versículos (Share API)
- [ ] Deeplinks (bibliainteligente://verso/juan/3/16)
- [ ] Biometría (Face ID/Fingerprint)
- [ ] Background sync

## 🎉 Resultado Final

Con estos scripts, puedes:

1. ✅ Compilar para Android en 1 comando
2. ✅ Compilar para iOS en 1 comando
3. ✅ Instalar en dispositivo real
4. ✅ Publicar en stores
5. ✅ Mantener una sola base de código

**Tiempo total desde cero a APK**: ~15 minutos

---

**¡La aplicación móvil está lista! 🎉📱**

Desarrollado con ❤️ para llevar la Biblia a todos los dispositivos.

