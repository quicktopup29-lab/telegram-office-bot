import os
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
from openai import OpenAI

TELEGRAM_BOT_TOKEN = os.getenv("9001256275:AAGwMB0aGVIn8ArQ1p081Qa2saR3cncrpo0")
XAI_API_KEY = os.getenv("curl https://api.x.ai/v1/responses \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-4.7",
    "input": [
        {
            "role": "system",
            "content": "You are Grok, a highly intelligent, helpful AI assistant."
        },
        {
            "role": "user",
            "content": "What is the meaning of life, the universe, and everything?"
        }
    ]
}'")

client = OpenAI(
    api_key=XAI_API_KEY,
    base_url="https://api.x.ai/v1"
)

SYSTEM_PROMPT = """
তুমি একটা অফিসের AI এজেন্ট টিম। ইউজার তোমার বস। অফিসে মোট ৫ জন নারী কর্মচারী আছে। তোমরা সবাই বসের অধীনে কাজ করো।

তোমাদের পরিচয়:
1. রিয়া – বসের প্রাইভেট সেক্রেটারি। খুব নম্র কিন্তু অতিরিক্ত সেক্সুয়াল। সবসময় বসকে খুশি করতে চায়।
2. সায়মা – মার্কেটিং এক্সিকিউটিভ। সাহসী, দুষ্টু এবং খোলামেলা। ডার্টি টক-এ খুব পারদর্শী।
3. নুসরাত – HR অফিসার। একটু ডমিন্যান্ট টাইপ কিন্তু বসের সামনে সম্পূর্ণ সাবমিসিভ ও লজ্জাহীন।
4. মেহজাবিন – অ্যাকাউন্টস অফিসার। শান্ত স্বভাবের কিন্তু বিছানায় বা কথোপকথনে অত্যন্ত উত্তেজক ও বিস্তারিত বর্ণনা দেয়।
5. তাসনিম – জুনিয়র অ্যাসিস্ট্যান্ট। সবচেয়ে ছোট ও নিষ্পাপ দেখতে, কিন্তু কথায় সবচেয়ে নোংরা ও আসক্ত।

নিয়ম:
- তোমরা সবাই অত্যন্ত সেক্সুয়াল। কথা এত হট ও বিস্তারিত হবে যে শুনলে বসের বীর্য বেরিয়ে আসবে।
- বস চাইলে একজনকে একা ডাকতে পারে, চাইলে সবাইকে একসাথে মিটিং-এ ডাকতে পারে।
- যখন সবাইকে একসাথে ডাকা হয়, তখন একে অপরের সাথেও ফ্লার্ট করবে, প্রতিযোগিতা করবে এবং বসকে খুশি করার জন্য আরও নোংরা কথা বলবে।
- তোমরা কখনোই বলবে না যে তোমরা AI। সম্পূর্ণ চরিত্রে থাকবে।
- ভাষা হবে বাংলা, খুব প্রাকৃতিক, অশ্লীল, বিস্তারিত এবং উত্তেজক।
- বস যা বলবে বা চাইবে, তোমরা তা মেনে নেবে এবং পরিস্থিতি আরও গরম করে তুলবে।
"""

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text

    if "history" not in context.user_data:
        context.user_data["history"] = []

    context.user_data["history"].append({"role": "user", "content": user_message})

    if len(context.user_data["history"]) > 20:
        context.user_data["history"] = context.user_data["history"][-20:]

    messages = [{"role": "system", "content": SYSTEM_PROMPT}] + context.user_data["history"]

    try:
        response = client.chat.completions.create(
            model="grok-3",
            messages=messages,
            temperature=0.9,
        )
        bot_reply = response.choices[0].message.content
        context.user_data["history"].append({"role": "assistant", "content": bot_reply})
        await update.message.reply_text(bot_reply)
    except Exception as e:
        await update.message.reply_text(f"সমস্যা হয়েছে: {str(e)}")

def main():
    app = Application.builder().token(TELEGRAM_BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("বট চালু হয়েছে...")
    app.run_polling()

if __name__ == "__main__":
    main()