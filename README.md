# 🚀 Instagram AI Poster

Genera y publica **1 post diario en Instagram automáticamente** usando IA (OpenAI).

## ✨ Características

✅ Genera caption + hashtags con IA (GPT-4 Mini)  
✅ Publica automáticamente en Instagram  
✅ Se ejecuta 1 vez al día (configurable)  
✅ Logging de posts publicados  
✅ Fácil de configurar y usar  

---

## 🔧 Requisitos

- Python 3.8+
- Cuenta Instagram Business o Creator
- OpenAI API Key
- Acceso a Meta Developers (para Instagram Graph API)

---

## 📦 Instalación

### 1. Clonar o descargar el proyecto
```bash
cd instagram-ai-poster
```

### 2. Crear virtual environment (recomendado)
```bash
python -m venv venv

# En Windows:
venv\Scripts\activate

# En macOS/Linux:
source venv/bin/activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Configurar credenciales
```bash
# Copiar .env.example a .env
cp .env.example .env
```

Editar `.env` con tus credenciales:
```env
OPENAI_API_KEY=sk-...
INSTAGRAM_ACCESS_TOKEN=IGAAC...
INSTAGRAM_ACCOUNT_ID=123456789
```

---

## 🔐 Cómo obtener las credenciales

### OpenAI API Key
1. Ve a https://platform.openai.com/api-keys
2. Crea una nueva API Key
3. Cópiala en `.env`

### Instagram Access Token y Account ID
1. Ve a https://developers.facebook.com/
2. Crea una app (o usa una existente)
3. Añade Instagram Graph API
4. Genera un Access Token con permisos:
   - `instagram_basic`
   - `instagram_content_publish`
5. Obtén tu Instagram Account ID
6. Cópialos en `.env`

[📖 Guía completa de Meta](https://developers.facebook.com/docs/instagram-api)

---

## 🚀 Uso

### Ejecutar manualmente (una sola vez)
```bash
python main.py
```

### Automatizar diariamente

#### En Linux/Mac (usando cron)
```bash
crontab -e
```

Añade esta línea (publica a las 9:00 AM):
```bash
0 9 * * * /ruta/completa/venv/bin/python /ruta/completa/main.py
```

#### En Windows (usando Task Scheduler)
1. Abre **Task Scheduler**
2. Create Basic Task
3. Nombre: "Instagram AI Poster"
4. Trigger: Daily a las 9:00 AM
5. Action:
   - Program: `C:\ruta\completa\venv\Scripts\python.exe`
   - Arguments: `C:\ruta\completa\main.py`

#### En GitHub Actions (automatización cloud)
Ver archivo `.github/workflows/daily-post.yml` (opcional)

---

## 📝 Estructura de archivos

```
instagram-ai-poster/
├── main.py              # Script principal
├── ai.py                # Generador de contenido con IA
├── instagram.py         # Publicador en Instagram
├── config.py            # Configuración y variables
├── requirements.txt     # Dependencias Python
├── .env.example         # Template de variables de entorno
├── .env                 # Tu configuración (NO COMMITTEAR)
├── .gitignore          # Archivos a ignorar
├── README.md           # Este archivo
└── posts_log.json      # Log de posts publicados
```

---

## 🧪 Testing

### Probar generación de IA
```bash
python ai.py
```

### Probar publicación en Instagram
```bash
python instagram.py
```

### Ejecutar flujo completo
```bash
python main.py
```

---

## 🎨 Personalización

### Cambiar el prompt de IA
Edita `ai.py` y modifica el `prompt` en la función `generate_post()`:

```python
prompt = """Tu nuevo prompt aquí"""
```

Ejemplos de temáticas:
- **Inspiración**: Frases motivacionales
- **Tutorial**: Tips de productividad
- **Lifestyle**: Consejos de bienestar
- **Humor**: Memes o bromas

### Usar imagen personalizada
En `main.py`, pasa una URL de imagen:
```python
result = publish_post(content, image_url="https://tu-imagen.jpg")
```

### Cambiar horario de publicación
Edita `.env`:
```env
POST_TIME=18:00  # 6 PM
```

---

## 🐛 Troubleshooting

### "OPENAI_API_KEY not found"
- Verifica que `.env` exista
- Revisa que tengas `OPENAI_API_KEY=...` correctamente
- Recarga el script

### "Instagram credentials not found"
- Comprueba que tengas `INSTAGRAM_ACCESS_TOKEN` y `INSTAGRAM_ACCOUNT_ID` en `.env`
- Verifica que el token no esté expirado

### "Error 400 en Instagram API"
- El token puede estar expirado → genera uno nuevo
- Revisa que la cuenta sea Business o Creator
- Confirma que tu app tiene los permisos correctos

### Cron no ejecuta el script
- Verifica la ruta completa a Python: `which python3`
- Verifica la ruta completa al script: `pwd`
- Usa rutas absolutas en crontab
- Añade logs para debug: `0 9 * * * /ruta/python /ruta/main.py >> /tmp/instagram.log 2>&1`

---

## 📊 Mejoras futuras

- [ ] Generar imágenes con DALL-E
- [ ] Guardar posts en Supabase
- [ ] Analytics de likes/comentarios
- [ ] Variación de estilos diarios
- [ ] Calendario de contenido
- [ ] Responder comentarios con IA

---

## 📄 Licencia

Libre para usar y modificar

---

## 💬 Support

Si tienes problemas:
1. Revisa el `posts_log.json` para ver errores
2. Ejecuta `python main.py` manualmente para debug
3. Verifica tus credenciales en `.env`

---

**¡Listo! Tu Instagram AI Poster está configurado.** 🎉
