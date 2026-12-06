import telebot
from telebot.types import LabeledPrice

import os
import telebot
from telebot.types import LabeledPrice

BOT_TOKEN = os.environ.get("BOT_TOKEN")TARGET_URL = "https://t.me/+b1hfkosc8FE5ZTZl"  # Or dynamically generate a 1-use invite link
PRICE_IN_STARS = 4000

bot = telebot.TeleBot(BOT_TOKEN)

# 1. Triggered when user clicks https://t.me/YourBotName?start=unlock
@bot.message_handler(commands=['start'])
def send_star_invoice(message):
    bot.send_invoice(
        chat_id=message.chat.id,
        title="Full Access Pass",
        description="One-time payment to unlock immediate access to the page.",
        invoice_payload="one_time_access_5000",
        provider_token="",  # Must be empty for Telegram Stars
        currency="XTR",     # Currency code for Telegram Stars
        prices=[LabeledPrice(label="One-Time Access", amount=PRICE_IN_STARS)]
    )

# 2. Mandatory check before Telegram processes the Stars
@bot.pre_checkout_query_handler(func=lambda query: True)
def approve_checkout(pre_checkout_query):
    bot.answer_pre_checkout_query(pre_checkout_query.id, ok=True)

# 3. Triggered immediately after payment succeeds
@bot.message_handler(content_types=['successful_payment'])
def deliver_access(message):
    bot.send_message(
        message.chat.id,
        f"✅ Payment of {PRICE_IN_STARS} Stars received!\n\nHere is your immediate access link:\n{TARGET_URL}"
    )

bot.infinity_polling()