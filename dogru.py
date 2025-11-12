import telepot
import time

# --- Kullanıcıdan giriş al ---
TOKEN = input("🔑 Bot Tokeninizi girin: ").strip()
CHAT_ID = input("💬 Chat ID veya kanal adı (@kanaladı): ").strip()

# Chat ID sayısal ise string değil integer olmalı
try:
    if CHAT_ID.startswith("@"):
        pass
    else:
        CHAT_ID = int(CHAT_ID)
except:
    print("⚠️ Geçersiz Chat ID formatı!")
    exit()

# --- Bot başlat ---
bot = telepot.Bot(TOKEN)

print("\n✅ Bot başlatıldı! Şimdi otomatik mesaj gönderilecek.\n")

MESSAGE = "🤖 Merhaba! Bot başarıyla çalışıyor."
INTERVAL = 10  # saniye

# Test mesajı
try:
    bot.sendMessage(CHAT_ID, MESSAGE)
    print("📨 Test mesajı gönderildi.")
except Exception as e:
    print("❌ Mesaj gönderilemedi:", e)
    exit()

# --- Sürekli gönderim döngüsü ---
while True:
    try:
        bot.sendMessage(CHAT_ID, MESSAGE)
        print("🟢 Mesaj gönderildi!")
    except Exception as e:
        print("🚫 Hata:", e)
    time.sleep(INTERVAL)
