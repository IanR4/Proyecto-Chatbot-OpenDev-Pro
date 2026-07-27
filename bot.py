import os
from dotenv import load_dotenv
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

# Carga las variables de entorno desde el archivo .env
load_dotenv()

app = App(token=os.environ["SLACK_BOT_TOKEN"])

TEMPLATE_LINK = os.environ["MINUTAS_TEMPLATE_LINK"]
ARQ_TEMPLATE_LINK = os.environ["ARQUITECTURA_TEMPLATE_LINK"]
DISENO_TEMPLATE_LINK = os.environ["DISENO_TEMPLATE_LINK"]


def build_response(text):
    """Genera la respuesta según el texto recibido (compartido por DM y menciones)."""
    if "clear" in text:
        return "⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n⠀\n"
    elif "arquitectura" in text or "documento" in text or "software" in text or "diseño" in text:
        return (
            "El *Documento de Arquitectura* es un documento clave que especifica la arquitectura con la cual se construye la solución. "
            "Este documento es fundamental para *formalizar los requerimientos de arquitectura* (de análisis, de diseño y de implementación) "
            "y debe ser resguardado en el repositorio del Sistema de Gestión Integrado (SGI) según la nomenclatura y ubicación definidas para estos documentos.\n\n"
            "Además, el *proceso de desarrollo* incluye la verificación interna del Documento de Arquitectura, así como la validación con el cliente, "
            "siguiendo las guías de verificación y validación establecidas. Es importante que este documento se *mantenga actualizado* y que se realicen "
            "*revisiones periódicas* para asegurar su relevancia y precisión.\n\n"
            "En el contexto de desarrollo ágil, el Documento de Arquitectura se considera un documento vivo, lo que significa que se actualiza de manera "
            "continua durante el ciclo de vida del proyecto.\n\n"
            "Fuentes consultadas: \n"
            f"<{ARQ_TEMPLATE_LINK}|Documento de arquitectura>\n"
            f"<{DISENO_TEMPLATE_LINK}|Documento de diseño del software>"
        )
    elif "minuta" in text or "template" in text:
        return (
            f"El *template de minuta* es un documento que se utiliza para registrar de manera formal los *acuerdos y decisiones* tomadas durante una reunión.\n\n"
            f"Este template es *esencial* para asegurar que todos los participantes estén alineados y que se mantenga un *registro claro* de los puntos discutidos.\n\n"
            f"También es parte de un conjunto de herramientas que facilitamos para mejorar la *gestión de proyectos* y la *comunicación entre equipos*.\n\n"
            f"Acá te paso el link: <{TEMPLATE_LINK}|Template de minuta>"
        )
    else:
        return "Lo siento, no dispongo de esa información en este momento."


@app.event("message")
def handle_dm(event, say):
    """Se dispara cada vez que el bot recibe un mensaje directo (evento message.im)."""

    # Solo nos interesan los mensajes directos (DM), no los de canales
    if event.get("channel_type") != "im":
        return

    # Ignoramos mensajes que vengan de otros bots (para evitar loops)
    if event.get("bot_id"):
        return

    text = event.get("text", "").lower()
    say(build_response(text))


@app.event("app_mention")
def handle_mention(event, say):
    """Se dispara cuando mencionan al bot en un canal (ej: @ChatBot dame el template)."""

    text = event.get("text", "").lower()
    say(build_response(text))


if __name__ == "__main__":
    handler = SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"])
    print("Bot corriendo... (Ctrl+C para detener)")
    handler.start()