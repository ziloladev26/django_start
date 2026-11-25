from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
from telegram import ReplyKeyboardMarkup,KeyboardButton
from geo_name import get_location_name
ADMIN_ID=445773929


def start_command(update,context):
    user_id=update.message. from_user.id
    update.message.reply_text(text=f"sizning chat_id:'445773929' {user_id}")

def send_video(update,context):
    print(update.message.from_user.id)
    update.message.reply_text(text=f"https://youtu.be/qqRYkcta6IE?list=PLQnliOFIspQX Zkt 8teMRsdY4BX6")

def show_menu(update,context):
    buttons = [
        [KeyboardButton(text="Send Contact",request_contact=True),
         KeyboardButton(text="Send Location",request_location=True)],
        [KeyboardButton(text="Menu 3"),KeyboardButton(text="Menu 4")]
    ]
    update.message.reply_text(
        text="Menu",
        reply_markup=ReplyKeyboardMarkup(buttons,resize_keyboard=True,one_time_keyboard=True)
    )

def massage_handler(update,context):
    message = update.message.text

    if message=='salom':
        update.message.reply_text(text=f"Sizning xabaringiz!")
    elif message=='xayr':
        update.message.reply_text(text=f"yaxshi qol!")
    else:
        update.message.reply_text(text=f"Tushunmadim?")




def contact_handler(update,context):
    if update.message.contact:
        phone_number =(update.message.contact.phone_number)

        update.massage.reply_text(
             text=f"936322206:{phone_number}"
        )


        context.bot.send_message(
        chat_id=ADMIN_ID,
        text=f"93632206:{phone_number}"
        )
    else:
      update.massage.reply_text(
        text=f"kontakt yuboring"
      )


def location_handler(update,context):
    location = update.message.location

    address = get_location_name(location.latitude,location.longitude
                                )
    context.bot.send_message(
        chat_id=ADMIN_ID,
        text=address
    )
    context.botыф.send_location(
        chat_id=ADMIN_ID,
        latitude = location.latitude,
        longitude = location.longitude,
    )
    #update.message.reply_location(latitude=location.latitude,longitude=location.longitude)



def main():
    updater =Updater(token="8914771982:AAHQ9kkyjdNtZzvU864Uv9uIRs0zZ94j-Yk")
    dispatcher = updater.dispatcher

    dispatcher.add_handler(CommandHandler('start',start_command))
    dispatcher.add_handler(CommandHandler('menu',show_menu))
    dispatcher.add_handler(MessageHandler(Filters.contact, contact_handler))
    dispatcher.add_handler(MessageHandler(Filters.location, location_handler))
    dispatcher.add_handler(MessageHandler(Filters.text,massage_handler))


    updater.start_polling()
    updater.idle()


if __name__ == '__main__':
    main()


