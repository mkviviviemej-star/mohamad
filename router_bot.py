from telegram import Bot
from ping3 import ping
import time

# --- إعداد البوت ---
TOKEN = "8383805638:AAEsNFKKmcPy7IUE-sccDT4Mr0lb60yb0Ks"  # توكن البوت
CHAT_ID = "8300597798"        # الـChat ID الخاص بك
bot = Bot(token=TOKEN)

# --- قائمة لحفظ الأجهزة المتصلة ---
connected_devices = set()

# --- مسح الشبكة الداخلية ---
def scan_network():
    base_ip = "192.168.1."
    for i in range(2, 255):
        ip = base_ip + str(i)
        response = ping(ip, timeout=0.5)
        if response:
            if ip not in connected_devices:
                connected_devices.add(ip)
                bot.send_message(chat_id=CHAT_ID, text=f"جهاز جديد متصل: {ip}")

# --- حلقة مستمرة للتفحص ---
while True:
    scan_network()
    time.sleep(60)  # يفحص كل دقيقة
