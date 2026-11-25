import logging
import os

from telegram import ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, ConversationHandler
import sqlite3
from geo_name import get_location_name

from ptb2 import updater

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',level=logging.INFO)

connection = sqlite3.connect('users.db')
c=connection.cursor()

c.execute("""CREATE TABLE IF NOT EXISTS users 
(phone_number TEXT PRIMARY KEY,
first_name TEXT,
last_name TEXT,
age INTEGER,
gender TEXT,
address TEXT,
latitude REAL,
longitude REAL,
);
""")

connection.commit()


def start(update,context):
    reply_text = 'Welcome!telefon raqamingizni kiriting:'
    reply_markup = ReplyKeyboardMarkup([
        [KeyboardButton(text="Telefon kontaktingizni ulashing",request_contact=True)]
        ], resize_keyboard=True,one_time_keyboard=True)
    context.bot.send_message(chat_id=update.effective_chat.id,text=reply_text,reply_markup=reply_markup)
    logging.info(f"user-{update.effective_user.id}started")

    return'PHONE_NUMBER'
def phone_number(update,context):
    phone_number = update.message.contact.phone_number
    context.user_data['phone_number']=phone_number
    update.message.reply_text('Raxmat! Ismingiz nima?')
    return'FIRST_NAME'

def first_name(update,context):
    first_name = update.message.text
    context.user_data['first_name']=first_name
    update.message.reply_text('Raxmat! Familyangiz nima?')
    return'LAST_NAME'

def last_name(update,context):
    last_name = update.message.text
    context.user_data['last_name']=last_name
    update.message.reply_text('Raxmat! Yoshingiz?')
    return'AGE'

def age(update,context):
    age = update.message.text
    context.user_data['age']=age
    update.message.reply_text('Raxmat! Jinsingiz:erkak/ayol?')
    return'GENDER'

def gender(update,context):
    gender = update.message.text
    context.user_data['gender']=gender
    reply_markup = ReplyKeyboardMarkup([
        [KeyboardButton(text="lokatsiyanngizni ulashing",request_location=True)]
        ], resize_keyboard=True,one_time_keyboard=True)
    context.bot.send_message(chat_id=update.effective_chat.id,text=reply_markup)
    return'GEOLOCATION'

def address(update,context):
    address = update.message.text
    context.user_data['address']=address
    update.message.reply_text('Raxmat! Yoshingiz?')
    return

def geolocation(update,context):
    latitude = update.message.location.latitude
    longitude = update.message.location.longitude
    address = get_location_name(latitude,longitude)
    context.user_data['latitude']=latitude
    context.user_data['longitude']=longitude
    context.user_data['address']=address

    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute("INSERT INTO user VALUES(?,?,?,?,?,?,?)",(
        context.user_data['phone_number'],
        context.user_data['first_name'],
        context.user_data['last_name'],
        context.user_data['age'],
        context.user_data['gender'],
        context.user_data['address'],
        context.user_data['latitude'],

    )
              )
    conn.commit()
    conn.close()
    logging.info("User Registered")
    update.message.reply_text("Ro`yxatdan o`tganingiz uchun Rahmat!")
    update.message.reply_text(f"""
            phone: {context.user_data['phone_number']}
            first_name: {context.user_data['first_name']}
            last_name: {context.user_data['last_name']}
            age: {context.user_data['age']}
            gender: {context.user_data['gender']}
            address: {context.user_data['address']}
            latitude: {context.user_data['latitude']}
            """)
    return ConversationHandler.END

def cancel(update,context):
    update.message.reply_text("Bekor qilinda!")
    return ConversationHandler.END

def main():
    updater = Updater(token="8914771982:AAHQ9kkyjdNtZzvU864Uv9uIRs0zZ94j-Yk")
    dispatcher = updater.dispatcher

    conv_handler = ConversationHandler(
       entry_points = [CommandHandler('start', start)],

       states= {
           'PHONE_NUMBER':[MessageHandler(Filters.contact & ~Filters.command,phone_number)],
           'FIRST_NAME':[MessageHandler(Filters.text & ~Filters.command,first_name)],
           'LAST_NAME':[MessageHandler(Filters.text & ~Filters.command,last_name)],
           'AGE':[MessageHandler(Filters.text & ~Filters.command,age)],
           'GENDER':[MessageHandler(Filters.text & ~Filters.command,gender)],
           'GEOLOCATION':[MessageHandler(Filters.location & ~Filters.command,geolocation)],
       },
       fallbacks=[CommandHandler('cancel', cancel)],
    )
    dispatcher.add_handler(conv_handler)
    updater.start_polling()




if __name__ == '__main__':
    main()


