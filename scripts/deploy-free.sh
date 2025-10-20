#!/bin/bash

# Script para preparar el proyecto para deploy GRATIS en Render.com
# Uso: ./scripts/deploy-free.sh

set -e

echo "🆓 Preparando Backend para Deploy GRATIS en Render.com"
echo "========================================================"
echo ""

# Verificar que estamos en la raíz del proyecto
if [ ! -d "backend" ] || [ ! -d "scripts" ]; then
    echo "❌ Error: Ejecuta este script desde la raíz del proyecto"
    exit 1
fi

# 1. Generar datos de la Biblia
echo "📖 Paso 1/5: Generando datos de la Biblia..."
if [ ! -d "backend/app/data/bible_split" ]; then
    echo "   Generando datos por primera vez..."
    cd scripts
    python prepare_data.py
    cd ..
    echo "   ✅ Datos generados"
else
    echo "   ✅ Datos ya existen"
fi

# 2. Verificar que hay datos
if [ ! -d "backend/app/data/bible_split" ] || [ -z "$(ls -A backend/app/data/bible_split)" ]; then
    echo ""
    echo "⚠️  ADVERTENCIA: No se encontraron datos de la Biblia"
    echo "   Coloca el archivo spaRV1909.usfx.xml en scripts/input/"
    echo "   y ejecuta: cd scripts && python prepare_data.py"
    echo ""
    read -p "¿Continuar sin datos? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# 3. Verificar archivos de configuración
echo ""
echo "🔧 Paso 2/5: Verificando archivos de configuración..."
files_ok=true

if [ ! -f "render.yaml" ]; then
    echo "   ❌ Falta render.yaml"
    files_ok=false
else
    echo "   ✅ render.yaml"
fi

if [ ! -f "backend/requirements.txt" ]; then
    echo "   ❌ Falta backend/requirements.txt"
    files_ok=false
else
    echo "   ✅ backend/requirements.txt"
fi

if [ "$files_ok" = false ]; then
    echo "   ❌ Faltan archivos de configuración"
    exit 1
fi

# 4. Git setup
echo ""
echo "📦 Paso 3/5: Preparando Git..."

if [ ! -d ".git" ]; then
    echo "   Inicializando repositorio Git..."
    git init
    git add .
    git commit -m "Initial commit - Biblia Inteligente Backend"
    echo "   ✅ Git inicializado"
else
    echo "   ✅ Git ya inicializado"
    
    # Commitear cambios si hay
    if [ -n "$(git status --porcelain)" ]; then
        echo "   Commiteando cambios..."
        git add .
        git commit -m "Update: Preparado para deploy en Render"
        echo "   ✅ Cambios commiteados"
    else
        echo "   ✅ No hay cambios pendientes"
    fi
fi

# 5. Verificar tamaño de archivos
echo ""
echo "📊 Paso 4/5: Verificando tamaño de datos..."
data_size=$(du -sh backend/app/data 2>/dev/null | cut -f1 || echo "0B")
echo "   Tamaño de datos: $data_size"

if [ ! -z "$data_size" ]; then
    echo "   ✅ Datos listos para subir"
fi

# 6. Instrucciones finales
echo ""
echo "✅ Paso 5/5: ¡Todo listo!"
echo ""
echo "========================================================"
echo "🚀 SIGUIENTE: Subir a GitHub y desplegar en Render"
echo "========================================================"
echo ""
echo "1️⃣  CREAR REPOSITORIO EN GITHUB:"
echo "   Ve a: https://github.com/new"
echo "   Nombre: biblia-inteligente"
echo ""
echo "2️⃣  CONECTAR Y SUBIR:"
echo "   git remote add origin https://github.com/TU_USUARIO/biblia-inteligente.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "3️⃣  DEPLOY EN RENDER (100% GRATIS):"
echo "   1. Ve a: https://render.com/"
echo "   2. Sign up con GitHub (sin tarjeta)"
echo "   3. New > Web Service"
echo "   4. Conecta tu repo 'biblia-inteligente'"
echo "   5. Render detecta render.yaml automáticamente"
echo "   6. ¡Clic en 'Create Web Service'!"
echo ""
echo "4️⃣  CONFIGURAR (OPCIONAL):"
echo "   Si usas OpenAI (de pago):"
echo "   - En Render > Environment"
echo "   - Añade: OPENAI_API_KEY=tu-key"
echo ""
echo "   Si NO usas IA (solo búsquedas):"
echo "   - No añadas nada, funcionará sin IA"
echo ""
echo "⏰ NOTA: Plan gratis se duerme después de 15 min sin uso"
echo "   Primera petición tardará ~30 segundos en despertar"
echo ""
echo "📚 MÁS INFO: docs/FREE_CLOUD_DEPLOY.md"
echo ""
echo "========================================================"

# Mostrar estado final
echo ""
echo "📋 RESUMEN:"
echo "   ✅ Datos generados: $([ -d "backend/app/data/bible_split" ] && echo "Sí" || echo "No")"
echo "   ✅ Git inicializado: $([ -d ".git" ] && echo "Sí" || echo "No")"
echo "   ✅ Archivos config: render.yaml, requirements.txt"
echo "   📦 Tamaño total: $(du -sh . 2>/dev/null | cut -f1 || echo "?")"
echo ""
echo "🎉 ¡Todo listo para deploy GRATIS!"
echo ""

