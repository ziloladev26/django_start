import requests
token="8914771982:AAF36VJ29ztegcsFloCjqllbQi9yZFuu1xo"
method='sendDice'
response = requests.post(
url=f'https://api.telegram.org/bot{token}/{method}',

   data={'chat_id':445773929,
          'emoji':'=🏀'
}
).json()
print(response)

async def hello():
    print("hi")
    await requests.post(
url=f'https://api.telegram.org/bot{token}/{method}',

    data={'chat_id':445773929,'text':'Salom'}
).json()

    await requests.post(
url=f'https://api.telegram.org/bot{token}/{method}',

    data={'chat_id':445773929,'text':'Salom'}
).json()

print(response)
