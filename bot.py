import os
import re
import threading
import asyncio
import requests
from flask import Flask
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import google.generativeai as genai

# Servidor Flask para mantener activo Render
app = Flask('')

@app.route('/')
def home():
    return "Bot activo"

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)

# Credenciales
TELEGRAM_BOT_TOKEN = "8829472057:AAgoaZ_VUNt1F_g8razc5QiYJAyQigIQY9U"
VERCEL_TOKEN = "vcp_6ukPaHac1TaBbcnR0QTu1FpnqY53vzwB6HKeOZa9wCUvZv2SWzieu1SE"
GEMINI_API_KEY = "AQ.Ab8RN6I1097cQgskX3IZCd1ChH0ghJ9V3OUs1nFYn12thMQVwg"

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🚀 Envíame la idea de tu web y la desplegaré en Vercel.")

def deploy_to_vercel(project_name: str, html_code: str) -> str:
    url = "https://api.vercel.com/v13/deployments"
    headers = {"Authorization": f"Bearer {VERCEL_TOKEN}", "Content-Type": "application/json"}
    payload = {
        "name": project_name,
        "files": [{"file": "index.html", "data": html_code}],
        "projectSettings": {"framework": None}
    }
    response = requests.post(url, headers=headers, json=payload)
    if response.status_code in [200, 201]:
        return f"https://{response.json()['url']}"
    raise Exception(f"Error Vercel: {response.text}")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_prompt = update.message.text
    msg = await update.message.reply_text("🤖 Diseñando el sitio web con Gemini...")
    try:
        system_prompt = (
            "Crea un sitio web interactivo en un único archivo HTML con CSS y JS. "
            "Devuelve SOLO el código HTML."
        )
        response = model.generate_content(f"{system_prompt}\n\nRequerimiento: {user_prompt}")
        html_code = response.text
        if "```html" in html_code:
            html_code = html_code.split("```html")[1].split("```")[0].strip()
        elif "```" in html_code:
            html_code = html_code.split("```")[1].split("```")[0].strip()

        await msg.edit_text("🌐 Publicando en Vercel...")
        slug = re.sub(r'[^a-z0-9]', '', user_prompt.lower())[:12] or "app"
        live_url = deploy_to_vercel(f"site-{slug}", html_code)
        await msg.edit_text(f"✅ **¡Sitio Desplegado!**\n\n🔗 {live_url}", parse_mode="Markdown")
    except Exception as e:
        await msg.edit_text(f"❌ Error: {str(e)}")

def main():
    # Inicia Flask en un hilo independiente
    flask_thread = threading.Thread(target=run_flask)
    flask_thread.daemon = True
    flask_thread.start()

    # Construye e inicia la aplicación del bot
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    application.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()
            
