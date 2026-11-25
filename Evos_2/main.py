from telegram.ext import Updater,CommandHandler,CallbackQueryHandler,MessageHandler,filters
from database import Database
from register import cheсk
from messages import message_handler
ADMIN_ID = 445773929,
TOKEN ="8914771982:AAHQ9kkyjdNtZzvU864Uv9uIRs0zZ94j-Yk"

db = Database("db_evos.db")


def start_handler(update,context):
    cheсk(update,context)


def inline_handler(update,context):
    query = update.callback_query
    data_sp = str(query.data).split("_")

def contact_handler(update,context):
    message = update.message.contact.phone_number
    user = update.message.from_user
    #db_user = db.get_user_by_chat_id(user.id)
    db.update_user_data(user.id,"phone_number",message)
    cheсk(update,context)

def main():
    updater = Updater (TOKEN="8914771982:AAHQ9kkyjdNtZzvU864Uv9uIRs0zZ94j-Yk")
    dispatcher = updater.dispatcher

    dispatcher.add_handler(CommandHandler("start",start_handler))
    dispatcher.add_handler(MessageHandler(filters.text,message_handler))
    dispatcher.add_handler(MessageHandler(filters.contact,contact_handler))
    dispatcher.add_handler(CallbackQueryHandler(inline_handler))

    updater.start_polling()
    updater.idle()


if __name__ == "__main__":
    main()