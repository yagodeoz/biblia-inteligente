# 📱 Inicio Rápido - App Móvil

Guía rápida para compilar la aplicación móvil en **menos de 15 minutos**.

## ⚡ TL;DR

```bash
# 1. Setup inicial (solo una vez)
cd frontend
npm run mobile:setup

# 2. Compilar para Android
npm run mobile:build:android

# 3. Compilar para iOS (solo macOS)
npm run mobile:build:ios

# 4. O abrir en IDE nativo
npm run mobile:android    # Android Studio
npm run mobile:ios        # Xcode
```

## 📋 Prerrequisitos

### Para Android
- ✅ [Android Studio](https://developer.android.com/studio) instalado
- ✅ JDK 11+ instalado
- ✅ Android SDK configurado

### Para iOS (solo macOS)
- ✅ [Xcode](https://apps.apple.com/app/xcode/id497799835) instalado
- ✅ CocoaPods instalado: `sudo gem install cocoapods`

## 🚀 Pasos

### 1️⃣ Setup Inicial (Primera vez)

```bash
cd frontend
npm run mobile:setup
```

Esto instalará:
- Capacitor (convierte web → móvil)
- Plugins nativos
- Plataformas Android/iOS

**Tiempo**: ~5 minutos

### 2️⃣ Compilar Android

```bash
# Opción A: Build automático
npm run mobile:build:android

# Opción B: Abrir Android Studio
npm run mobile:android
# Luego: Build > Generate Signed Bundle / APK
```

El APK se generará en:
```
frontend/android/app/build/outputs/apk/debug/app-debug.apk
```

**Tiempo**: ~5 minutos (primera vez)

### 3️⃣ Compilar iOS (macOS)

```bash
# Opción A: Build para simulador
npm run mobile:build:ios

# Opción B: Abrir Xcode
npm run mobile:ios
# Luego: Product > Run
```

**Tiempo**: ~5 minutos (primera vez)

## 📱 Instalar en Dispositivo

### Android

```bash
# Via USB (activa "Depuración USB" en tu teléfono)
adb install frontend/android/app/build/outputs/apk/debug/app-debug.apk

# O simplemente:
npm run mobile:run:android
```

### iOS

```bash
# Conecta tu iPhone y ejecuta:
npm run mobile:run:ios

# O usa Xcode:
# Product > Destination > Tu iPhone > Product > Run
```

## 🔄 Workflow de Desarrollo

```bash
# 1. Haces cambios en el código React
vim frontend/src/pages/Home.tsx

# 2. Sincronizas con móvil
cd frontend
npm run mobile:sync

# 3. Ejecutas en dispositivo
npm run mobile:run:android  # o mobile:run:ios
```

## 🎨 Personalizar App

### Cambiar Nombre
Edita `frontend/capacitor.config.ts`:
```typescript
appName: 'Mi Biblia'
```

### Cambiar ID de Bundle
```typescript
appId: 'com.miempresa.biblia'
```

### Cambiar Icono
1. Coloca tu icono en `frontend/resources/icon.png` (1024x1024px)
2. Ejecuta: `npx capacitor-assets generate`

### Cambiar Splash Screen
1. Coloca tu splash en `frontend/resources/splash.png` (2732x2732px)
2. Ejecuta: `npx capacitor-assets generate`

## ⚙️ Configuración para Producción

### Android

1. **Generar Keystore** (una sola vez):
   ```bash
   keytool -genkey -v -keystore biblia.keystore \
     -alias biblia -keyalg RSA -keysize 2048 -validity 10000
   ```

2. **Configurar signing**:
   Edita `frontend/android/app/build.gradle` (ver `mobile/README.md`)

3. **Build release**:
   ```bash
   npm run mobile:build:android:release
   ```

### iOS

1. **Configurar Team**:
   - Abre Xcode
   - Signing & Capabilities
   - Selecciona tu Team

2. **Archive para App Store**:
   - Product > Archive
   - Distribute App > App Store Connect

## 🐛 Solución de Problemas

### "Command not found: npx"
```bash
npm install -g npm@latest
```

### "Could not find or load main class" (Android)
```bash
cd frontend/android
./gradlew clean
```

### "Pod install failed" (iOS)
```bash
cd frontend/ios/App
pod deintegrate
pod install
```

### App no se conecta al backend
Edita `frontend/src/hooks/useApi.ts`:
```typescript
const API_BASE_URL = 'https://tu-api-produccion.com';
// No uses localhost en móvil
```

## 📊 Scripts Disponibles

```bash
npm run mobile:setup              # Setup inicial
npm run mobile:sync               # Build web + sync
npm run mobile:android            # Abrir Android Studio
npm run mobile:ios                # Abrir Xcode
npm run mobile:run:android        # Ejecutar en Android
npm run mobile:run:ios            # Ejecutar en iOS
npm run mobile:build:android      # Build debug APK
npm run mobile:build:android:release  # Build release APK
npm run mobile:build:ios          # Build iOS simulator
```

## 📚 Más Información

- **Guía completa**: `mobile/README.md`
- **Scripts**: `mobile/scripts/`
- **Documentación Capacitor**: https://capacitorjs.com

## 💡 Tips

1. **Primera compilación**: Es lenta (~10 min), las siguientes son rápidas (~2 min)
2. **Desarrollo**: Usa emuladores para iterar rápido
3. **Testing real**: Siempre prueba en dispositivos reales antes de publicar
4. **Backend**: Usa API en producción, no localhost
5. **Performance**: La app móvil es tan rápida como la web

## 🎉 Listo!

Con esto ya puedes tener tu app móvil instalada en tu teléfono.

**¿Preguntas?** Consulta `mobile/README.md` o abre un issue.

---

**Desarrollado con ❤️ para llevar la Biblia a cualquier dispositivo**

