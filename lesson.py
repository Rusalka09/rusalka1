import telebot
from telebot import types
import random
#
bot = telebot.TeleBot('8512684379:AAFaf-Nx5Lfe9nua8jL54XRRX5H2estFZS8')
#
# compliment = [
#     'Амии краш сынго',
#     'геветен кантет мечитке барып келсен',
#     'маймылга окшоп кетет экенсин ',
#     'геветен кетип калыптыр',
#     'ичип алдын беле ',
#     'ыймандуу бала экенсин',
# ]
#
# @bot.message_handler(commands=['start'])
# def start(message):
#     t = f'салам {message.from_user.first_name} !'
#     bot.send_message(message.chat.id,t)
#
#
#
# @bot.message_handler(content_types=['text'])
# def set_user(message):
#     if message.text == 'Hi':
#         bot.send_message(message.chat.id,'how ara you')
#     elif message.text == 'Pic':
#         bot.send_photo(message.chat.id,open('media/mountains-8490741_1280.jpg','rb'))
#     else:
#         bot.send_message(message.chat.id,'не понятно')
#
#
# @bot.message_handler(content_types=['photo'])
# def handler_photo(message):
#     # compliments = random.choice(compliment)
#     bot.send_message(message.chat.id,random.choice(compliment))
#
#
#
# bot.polling(none_stop=True)





@bot.message_handler(commands=['start'])
def start(messge):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.ReplyKeyboardMarkup('поздароватя')
    btn2 = types.ReplyKeyboardMarkup('задать вопрос')
    markup.add(btn1,btn2)
    bot.send_message(messge.chat.id,text='вебери кнопку',reply_markup=markup)



@bot.message_handler(content_types=['types'])
def func(message):
    if (message.text == "поздароваться"):
        bot.send_message(message.chat.id,text='привет...{message.from_user.first_name},я помошник')


    elif (message.text == "задать вопрос"):
            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            btn1 = types.ReplyKeyboardMarkup('ктоо мой создатель')
            btn2 = types.ReplyKeyboardMarkup('что я могу')
            btn3 = types.ReplyKeyboardMarkup('вернутся главную')
            markup.add(btn1,btn2,btn3)
            bot.send_message(message.chat.id,text="выбери вопрос",reply_markup=markup)



bot.polling(none_stop=True)

