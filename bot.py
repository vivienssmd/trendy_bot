import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# Токен и ID администратора берём из переменных окружения
TOKEN = os.environ['TOKEN']
ADMIN_ID = int(os.environ['ADMIN_ID'])

# Словарь для хранения состояния пользователей
# Если user_id в send_mode=True, следующее сообщение отправляется админу
send_mode = {}

# /start команда
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text_ru = (
        "Привет добро пожаловать в TrendyStoreMD\n"
        "Я помогу тебе выбрать желаемую вещь, аксессуар или обувь, "
        "пиши сюда свое сообщение для меня и я в скором времени свяжусь с тобой "
        "(вещь, бренд, размер, реплика или оригинал и свои вопросы).\n"
        "Введите команду /send для того, чтобы следующее ваше сообщение было передано мне, "
        "пишите всё одним предложением."
    )
    text_ro = (
        "Bună ziua, bine ai venit la TrendyStoreMD\n"
        "Te voi ajuta să alegi haina, accesoria sau încălțămintea dorită, "
        "scrieți-mi mesajul dvs. aici și vă voi contacta cât mai curând posibil "
        "(produs, marcă, dimensiune, copie sau original, precum și întrebările dvs.).\n"
        "Introduceți comanda /send pentru ca mesajul dvs. următor să-mi fie trimis, "
        "scrieți totul într-o singură propoziție."
    )
    await update.message.reply_text(text_ru + "\n\n" + text_ro)

# /send команда
async def send_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    send_mode[user_id] = True
    text_ru = (
        "Пишите что вы хотите заказать (бренд, размер, оригинал или реплика и название товара). "
        "После этого с вами свяжется администратор."
    )
    text_ro = (
        "Notați ce doriți să comandați (marcă, dimensiune, original sau replică și numele produsului), "
        "iar administratorul vă va contacta."
    )
    await update.message.reply_text(text_ru + "\n\n" + text_ro)

# Обработка сообщений
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    text = update.message.text

    if send_mode.get(user_id):
        # Пересылаем админу
        await context.bot.send_message(chat_id=ADMIN_ID, text=f"Сообщение от {update.message.from_user.first_name} ({user_id}):\n{text}")
        await update.message.reply_text("Ваше сообщение отправлено администратору ✅")
        send_mode[user_id] = False  # сбрасываем флаг
    else:
        # Сообщения без /send — можно просто ответить или игнорировать
        await update.message.reply_text("Чтобы отправить сообщение администратору, введите /send и затем напишите сообщение.")

# Главная функция
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("send", send_command))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))

    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
