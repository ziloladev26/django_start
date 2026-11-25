from telegram.ext import Updater, CommandHandler, MessageHandler, Filters

def start_func(update,context):
    update.message.reply_text(text="Hello")
    print(update.message.text)
    print(context.bot)
    print(update.message.from_user)


updater = Updater(token="8914771982:AAHQ9kkyjdNtZzvU864Uv9uIRs0zZ94j-Yk")
dispatcher = updater.dispatcher
dispatcher.add_handler(CommandHandler("start",start_func))
updater.start_polling()
updater.idle()

