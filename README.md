

# Telegram Echo Bot

Bu proje, Python ve `python-telegram-bot` kütüphanesi ile yazılmış bir **Telegram Echo Bot** örneğidir.
Bot, kullanıcıdan gelen mesajları aynen geri döndürür. Gelecekte Ollama API entegrasyonu ile AI cevabı verecek şekilde genişletilebilir.

---

## Özellikler

* Python ile yazılmış, modüler yapı
* Asenkron Telegram Bot API kullanımı (`python-telegram-bot`)
* Kullanıcıdan gelen mesajları geri döndüren **echo bot**
* `.env` dosyası ile gizli bilgilerin yönetimi
* Modüler dosya yapısı:

  * `main.py` → Bot giriş noktası
  * `handlers.py` → Mesaj işleme fonksiyonları
  * `utils.py` → Yardımcı fonksiyonlar (örn. `send_to_ollama`)
* PEP8 uyumlu ve yorum satırları ile açıklamalı

---

## Dosya Yapısı

```
telegram-bot/
│
├─ main.py          # Botun giriş noktası
├─ handlers.py      # Mesaj ve komut handler’ları
├─ utils.py         # Yardımcı fonksiyonlar (örn. send_to_ollama)
├─ requirements.txt # Python bağımlılıkları
├─ .env.example     # Örnek environment değişkenleri
└─ README.md        # Bu dosya
```

---

## Kurulum Adımları

1. **Python 3.11+ veya 3.13 kurulu olduğundan emin olun**

2. **Sanal ortam oluşturun (önerilir)**

```bash
python -m venv venv
```

ve aktif edin:

* Windows:

```bash
venv\Scripts\activate
```

* Mac/Linux:

```bash
source venv/bin/activate
```

3. **Bağımlılıkları yükleyin**

```bash
pip install -r requirements.txt
```

4. **.env dosyasını oluşturun**

`.env.example` dosyasını kopyalayın ve gerekli tokenları doldurun:

```bash
cp .env.example .env   # Windows PowerShell: copy .env.example .env
```

`.env` dosyası içeriği:

```
TELEGRAM_BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN
OLLAMA_API_URL=http://localhost:11434/api/generate
OLLAMA_MODEL=llama2
```

* `TELEGRAM_BOT_TOKEN` → Telegram BotFather’dan aldığınız bot token
* `OLLAMA_API_URL` ve `OLLAMA_MODEL` → Şimdilik placeholder, ileride API çağrıları için

---

## Botu Çalıştırma

```bash
python main.py
```

* Konsolda: `"Bot çalışıyor. Çıkmak için Ctrl+C basın."` mesajını göreceksiniz.
* Telegram üzerinden bot ile sohbet edebilirsiniz. Gönderdiğiniz mesajlar aynen geri dönecektir.

---

## Dosya Açıklamaları

### main.py

* Botu başlatır ve durdurur
* Async çalışma akışını yönetir (`initialize`, `start`, `start_polling`, `shutdown`)

### handlers.py

* Telegram mesaj ve komutlarını işleyen fonksiyonları içerir
* `setup_handlers(application)` fonksiyonu ile tüm handler’lar bot’a eklenir

### utils.py

* Yardımcı fonksiyonlar için ayrılmıştır
* Örnek: `send_to_ollama(prompt: str) -> str`
  Şimdilik: `"AI cevabı: {prompt}"` döndürür
* İleride Ollama API çağrısı yapılabilir

---

## Bağımlılıklar (`requirements.txt`)

* python-telegram-bot>=20.0
* python-dotenv

```txt
python-telegram-bot>=20.0
python-dotenv
```

---

## Notlar

* Python 3.11 veya 3.13 önerilir
* Windows kullanıcıları, **RuntimeError: event loop is already running** hatası almamak için async `_run()` fonksiyonu kullanılmıştır
* Bot durdurmak için Ctrl+C basabilirsiniz

---

## Geliştirme ve Genişletme

* `utils.send_to_ollama` fonksiyonunu gerçek Ollama API çağrısı ile değiştirin
* Yeni komutlar veya mesaj işleme logic’i `handlers.py` içinde ekleyin
* Logging seviyesini değiştirmek için `logging.basicConfig(level=logging.DEBUG)` kullanabilirsiniz


