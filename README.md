# Bot Minutas — Slack Bot (PoC)

Prueba de concepto de un chatbot de Slack hardcodeado. Responde por mensaje directo (DM) o por mención en un canal, entregando links a documentos/templates según palabras clave.

## Repositorio

```
bot-minutas/
├── bot.py              # Código principal del bot
├── .env                # Variables de entorno (tokens y links) — NO subir a git
├── .env.example        # Plantilla de referencia para .env
├── requirements.txt    # Dependencias de Python
└── README.md           # Este archivo
```

> Si vas a subir este proyecto a un repositorio Git, agregá un archivo `.gitignore` con la línea `.env` para no exponer tus tokens.

## Requisitos previos

- Python 3.10 o superior instalado (`python --version` para verificar)
- Una app de Slack ya creada en [api.slack.com/apps](https://api.slack.com/apps) con la siguiente configuración:

  **Socket Mode** (Settings → Socket Mode)
  Permite que el bot reciba mensajes en tiempo real a través de una conexión directa (WebSocket), sin necesidad de tener un servidor con una URL pública. Ideal para correr el bot localmente, como en esta PoC. Al activarlo, genera un **App-Level Token** (`xapp-...`).

  **Bot Token Scopes** (OAuth & Permissions → Scopes → Bot Token Scopes)
  Son los permisos que tiene el bot para actuar dentro de Slack. Cada uno habilita una capacidad puntual:
  - `chat:write` → le permite al bot **enviar mensajes**. Sin este scope, el bot podría "escuchar" pero nunca "responder".
  - `im:history` → le permite **leer el historial de mensajes directos (DMs)** donde participa el bot. Es lo que le permite ver qué texto le escribiste para poder interpretarlo.
  - `im:read` → le permite **ver información básica de las conversaciones de DM** (por ejemplo, que existen y quién participa), necesario para que el bot pueda operar en esos canales de mensaje directo.
  - `app_mentions:read` → le permite **detectar cuándo lo mencionan** (`@NombreDelBot`) en un canal.

  **Event Subscriptions** (Event Subscriptions → Subscribe to bot events)
  Los "eventos" son las notificaciones que Slack le manda al bot cuando pasa algo. Acá le decimos a qué eventos queremos que el bot reaccione:
  - `message.im` → se dispara cada vez que llega un **mensaje directo** al bot. Es el gatillo que activa la función que lee DMs.
  - `app_mention` → se dispara cada vez que **mencionan al bot en un canal**. Es el gatillo que activa la función que responde menciones.
  
  Nota: tener el *scope* (permiso) no alcanza por sí solo — también hace falta suscribirse al *evento* correspondiente para que Slack le avise al bot cuando ocurre.

  **App Home → Messages Tab** (App Home → Show Tabs)
  Habilita la pestaña de mensajes directos del bot en Slack. Si está desactivada, a los usuarios ni siquiera les aparece la opción de escribirle un DM al bot (aparece el error "Sending messages to this app has been turned off").

  **Instalar la app en el workspace** (OAuth & Permissions → Install to Workspace)
  Es el paso que efectivamente activa todos los permisos configurados y genera el **Bot User OAuth Token** (`xoxb-...`), que es el que el bot usa para autenticarse y actuar como usuario dentro del workspace. Cada vez que se agrega un scope nuevo, hay que reinstalar para que el cambio tenga efecto.

## Instalación

1. Cloná o descargá este proyecto en una carpeta local.

2. Instalá las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

3. Renombrá `.env.example` a `.env` y completá con tus valores reales:
   ```
   SLACK_BOT_TOKEN=xoxb-...
   SLACK_APP_TOKEN=xapp-...
   MINUTAS_TEMPLATE_LINK=https://docs.google.com/...
   ARQUITECTURA_TEMPLATE_LINK=https://docs.google.com/...
   DISENO_TEMPLATE_LINK=https://docs.google.com/...
   ```

## Cómo correr el bot

```bash
python bot.py
```

Si todo está bien configurado, vas a ver en la terminal:
```
Bot corriendo... (Ctrl+C para detener)
```

Dejá esa terminal abierta mientras quieras que el bot esté activo. Para detenerlo, `Ctrl + C`.

## Cómo usarlo

**Por mensaje directo:** abrí un DM con el bot en Slack y escribile.

**Por mención en un canal:** invitá al bot al canal (`/invite @NombreDelBot`) y mencionalo:
```
@NombreDelBot dame el template de minutas
```

### Consultas disponibles (hardcodeadas)

| Palabra clave detectada | Respuesta |
|---|---|
| `minuta` o `template` | Info + link al template de minutas |
| `arquitectura`, `documento`, `software` o `diseño` | Info + links al Documento de Arquitectura y de Diseño de Software |
| `clear` | Limpia visualmente el chat (líneas en blanco) |
| Cualquier otra cosa | Mensaje genérico de "no dispongo de esa información" |

## Cómo agregar una nueva consulta hardcodeada

1. Agregá un nuevo `elif` en la función `build_response()` dentro de `bot.py`, con la(s) palabra(s) clave y el texto de respuesta.
2. Si la respuesta incluye un link, agregá una nueva variable de entorno en `.env` y `.env.example`, y cargala en `bot.py` con `os.environ["NOMBRE_VARIABLE"]`.
3. Reiniciá el bot (`Ctrl+C` y `python bot.py` de nuevo) para que tome los cambios.

## Notas de seguridad

- Nunca compartas el contenido de `.env` (tiene tokens sensibles). Si un token se expone accidentalmente, regenéralo desde [api.slack.com/apps](https://api.slack.com/apps) (OAuth & Permissions para el Bot Token, Basic Information para el App Token).
- Este proyecto es una **prueba de concepto**: no tiene manejo de errores robusto, logs, ni está pensado para producción. Corre localmente y depende de que la terminal esté abierta.

## Próximos pasos (si la PoC se aprueba)

- Alojar el bot en un servidor (Railway, Render, etc.) para que corra 24/7.
- Mover las respuestas hardcodeadas a una fuente editable (base de datos, hoja de cálculo) para no depender de tocar código.
- Evaluar integrar una IA para entender preguntas más variadas, no solo palabras clave exactas.
