import telebot

TOKEN = '8829472057:AAGoaZ_VUNtlF_g8razc5QiYJAyQIgIQY9U'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_start(message):
    texto = (
        "¡Hola! Bienvenid@ a MiCreadorWeb. 🚀\n\n"
        "Elige una opción para ver detalles de nuestros paquetes:\n\n"
        "/basico - Sitio web básico ($1,000 MXN)\n"
        "/estilo - Sitio a tu estilo ($2,000 MXN)\n"
        "/premium - Sitio completo ($3,000 MXN)\n"
        "/cotizar - Hablar con un asesor"
    )
    bot.reply_to(message, texto)

@bot.message_handler(commands=['basico'])
def send_basico(message):
    texto = (
        "📌 *Plan Básico ($1,000 MXN)*\n\n"
        "• Landing Page (Página única)\n"
        "• Adaptable a celulares y laptops\n"
        "• Botón directo a WhatsApp\n"
        "• Entrega rápida\n\n"
        "👉 Presiona /cotizar para comenzar."
    )
    bot.reply_to(message, texto, parse_mode="Markdown")

@bot.message_handler(commands=['estilo'])
def send_estilo(message):
    texto = (
        "🎨 *Plan A Tu Estilo ($2,000 MXN)*\n\n"
        "• Hasta 3 secciones personalizadas\n"
        "• Integración con redes sociales\n"
        "• Formulario de contacto\n"
        "• Optimización de carga rápida\n\n"
        "👉 Presiona /cotizar para comenzar."
    )
    bot.reply_to(message, texto, parse_mode="Markdown")

@bot.message_handler(commands=['premium'])
def send_premium(message):
    texto = (
        "🚀 *Plan Premium ($3,000 MXN)*\n\n"
        "• Sitio web multi-página completo\n"
        "• Diseño 100% a la medida\n"
        "• Catálogo o botón de pagos\n"
        "• Configuración de dominio y hosting\n\n"
        "👉 Presiona /cotizar para comenzar."
    )
    bot.reply_to(message, texto, parse_mode="Markdown")

@bot.message_handler(commands=['cotizar'])
def send_cotizar(message):
    texto = (
        "💬 *Atención Personalizada*\n\n"
        "Escríbeme directamente para revisar los detalles de tu proyecto o déjame un mensaje con tu idea."
    )
    bot.reply_to(message, texto, parse_mode="Markdown")
if __name__ == '__main__':
    bot.infinity_polling()
    
