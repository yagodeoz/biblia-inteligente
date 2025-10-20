# 🤝 Guía de Contribución

¡Gracias por tu interés en contribuir a Biblia Inteligente! Este documento te guiará en el proceso.

## 🎯 Cómo Contribuir

### Reportar Bugs

Abre un issue con:
- Descripción clara del problema
- Pasos para reproducirlo
- Comportamiento esperado vs actual
- Capturas de pantalla si aplica
- Información del sistema (OS, Python/Node versiones)

### Sugerir Features

Abre un issue describiendo:
- El problema que resuelve
- La solución propuesta
- Alternativas consideradas
- Mockups si es UI

### Pull Requests

1. **Fork** el repositorio
2. **Crea una rama** desde `main`:
   ```bash
   git checkout -b feature/mi-feature
   ```
3. **Haz commits** descriptivos:
   ```bash
   git commit -m "feat: añade búsqueda semántica"
   ```
4. **Push** a tu fork:
   ```bash
   git push origin feature/mi-feature
   ```
5. **Abre un Pull Request**

## 📝 Estándares de Código

### Python (Backend)

- Usa Python 3.11+
- Sigue PEP 8
- Usa type hints
- Documenta funciones con docstrings
- Usa `black` para formatear

```bash
pip install black
black backend/
```

### TypeScript/React (Frontend)

- Usa TypeScript estricto
- Componentes funcionales con hooks
- Props interfaces para todos los componentes
- CSS con Tailwind utilities

```bash
npm run lint
```

### Commits

Usa [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` nueva característica
- `fix:` corrección de bug
- `docs:` cambios en documentación
- `style:` formato, sin cambios de código
- `refactor:` refactorización
- `test:` añadir tests
- `chore:` tareas de mantenimiento

## 🏗️ Estructura del Proyecto

```
backend/
  app/
    routes/      # Endpoints REST
    services/    # Lógica de negocio
    models/      # Schemas Pydantic
    utils/       # Utilidades
    
frontend/
  src/
    pages/       # Páginas principales
    components/  # Componentes UI
    hooks/       # Custom hooks
```

## 🧪 Testing

### Backend
```bash
cd backend
pytest
```

### Frontend
```bash
cd frontend
npm test
```

## 📚 Áreas para Contribuir

### Backend
- [ ] Implementar búsqueda semántica (FAISS)
- [ ] Añadir más traducciones de la Biblia
- [ ] Sistema de caché para IA
- [ ] Tests unitarios
- [ ] Autenticación de usuarios

### Frontend
- [ ] Comparador de versiones
- [ ] Modo sin conexión (PWA)
- [ ] Exportar a PDF
- [ ] Sistema de marcadores
- [ ] Tests E2E

### Scripts
- [ ] Soporte para otros formatos (OSIS, USX)
- [ ] Validación de datos
- [ ] Scripts de migración

### Documentación
- [ ] Tutoriales en video
- [ ] Más ejemplos de uso de API
- [ ] Guía de despliegue
- [ ] Internacionalización

## 🎨 UI/UX

Si contribuyes con UI:
- Mantén consistencia con diseño actual
- Usa componentes Tailwind existentes
- Soporta modo claro y oscuro
- Asegura accesibilidad (ARIA, keyboard nav)
- Responsive en mobile

## 📖 Documentación

- Actualiza README.md si cambias funcionalidad
- Añade docstrings en Python
- Comenta código complejo
- Actualiza openapi docs si cambias API

## ⚖️ Licencia

Al contribuir, aceptas que tu código se licencie bajo MIT.

## 🙏 Código de Conducta

- Sé respetuoso y constructivo
- Acepta crítica constructiva
- Enfócate en lo mejor para el proyecto
- No discrimines ni acoses

## 💬 Preguntas

¿Dudas antes de contribuir? Abre un issue con la etiqueta `question`.

---

**¡Gracias por hacer de Biblia Inteligente un mejor proyecto!** 🙌


