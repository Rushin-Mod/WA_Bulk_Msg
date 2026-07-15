# 📱 WhatsApp Bulk Sender

A modern desktop application for sending bulk WhatsApp messages through **WhatsApp Web** using **Python**, **Selenium**, and **CustomTkinter**.

> ⚠️ This project **does not use the official WhatsApp Business API**. It automates WhatsApp Web through Selenium, requiring the user to scan the QR code before sending messages.

---

## ✨ Features

- 🎨 Modern CustomTkinter GUI
- 📂 Import phone numbers from a text file
- 📝 Load message from a text file
- 📊 Live progress bar and statistics
- 📜 Real-time logging console
- ▶️ Start / Stop sending anytime
- 📱 QR Code login through WhatsApp Web
- 💾 Persistent Chrome profile (no repeated login)
- ⏱ Human-like randomized delays
- ☕ Automatic cooldown after every 20 messages
- ✅ Saves successful numbers to `sent.txt`
- ❌ Saves failed numbers to `failed.txt`

---

## 📷 Interface

| Left Panel | Right Panel |
|------------|-------------|
| File Selection | Live Logs |
| Progress Bar | Status Updates |
| Success/Failed Counter | Sending Activity |
| Start/Stop Button | Error Messages |

---

## 📁 Project Structure

```
WhatsApp-Bulk-Sender/
│
├── __pycache__/             # Python cache files
├── README.md                # Project documentation
│
├── main.py                  # Application entry point
├── gui.py                   # CustomTkinter graphical interface
├── whatsapp_sender.py       # Selenium automation backend
│
├── whatsapp_green.json      # CustomTkinter theme
├── icon.ico                 # Application icon
├── icon.png                 # Repository/app icon
│
├── numbers.txt              # Sample phone numbers
├── message.txt              # Sample message
├── sent.txt                 # Successfully messaged numbers
├── failed.txt               # Failed numbers
├── invalid.txt              # Invalid phone numbers
│
└── test_file.py             # Development/testing script
```

---


## 📦 Requirements

- Python 3.10+
- Google Chrome
- ChromeDriver (handled automatically)

Install dependencies:

```bash
pip install customtkinter selenium webdriver-manager
```

---

## 🚀 Running

```bash
python main.py
```

---

## 📄 Phone Numbers Format

Create a text file like this:

```
919876543210
919999999999
918888888888
```

One phone number per line.

Always include the **country code**.

---

## 💬 Message Format

Create a text file containing the message:

```
Hello!

This is a test message.

Regards,
John
```

Multi-line messages are fully supported.

---

## 🛠 How It Works

1. Launches Chrome.
2. Opens WhatsApp Web.
3. Waits for QR Code scan.
4. Loads phone numbers.
5. Loads message.
6. Opens each chat directly.
7. Sends the message.
8. Waits a random delay.
9. Repeats until complete.

---

## 🛡 Anti-Detection Measures

The application attempts to behave more like a human user by:

- Random 5–12 second delay between messages
- Random 60–180 second cooldown after every 20 messages
- Persistent browser profile
- Sequential message sending
- Graceful stop functionality

> These measures reduce automation patterns but **cannot guarantee account safety**.

---

## 📊 Output Files

### sent.txt

Contains successfully messaged phone numbers.

Example:

```
919876543210
919999999999
```

### failed.txt

Contains numbers that failed during sending.

Example:

```
918888888888
```

---

## ⚠ Disclaimer

This software is intended for educational and personal automation purposes.

- It is **not affiliated with WhatsApp or Meta**.
- It does **not** use the official WhatsApp Business API.
- Use responsibly and comply with WhatsApp's Terms of Service.
- Excessive messaging or spam may result in account restrictions.

The developer assumes no responsibility for misuse or consequences arising from the use of this software.

---

## 🔧 Built With

- Python
- CustomTkinter
- Selenium
- WebDriver Manager
- WhatsApp Web

---

## 👨‍💻 Author

**Rushin Modi**

If you find this project useful, consider giving it a ⭐ on GitHub!

---
