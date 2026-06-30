# 🛒 Amazon Price Tracker

An automated Python tool that monitors Amazon product prices and sends an **email alert** the moment a price drops below your target — so you never miss a deal.

---

## 🚀 Demo

> Set a target price → Script runs → Price drops → You get an email instantly.

```
Echo Dot (3rd Gen) is on sale for $29.99!
```

---

## ✨ Features

- 🔍 **Real-time price scraping** from any Amazon product URL
- 📬 **Automated email alerts** via Gmail SMTP when price hits your target
- 🔐 **Secure credential handling** using environment variables (no hardcoded secrets)
- 🧹 **Clean HTML parsing** with BeautifulSoup

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3 | Core language |
| `requests` | Fetching Amazon product page |
| `BeautifulSoup4` | Parsing HTML to extract price & title |
| `smtplib` | Sending email alerts via Gmail |
| `python-dotenv` | Managing credentials securely |

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/VjLucy2021/Amazon_Price_Tracker.git
cd Amazon_Price_Tracker
```

### 2. Install dependencies
```bash
pip install requests beautifulsoup4 python-dotenv
```

### 3. Create a `.env` file in the project root
```
FROM_EMAIL=your_gmail@gmail.com
PASSWORD=your_gmail_app_password
TO_EMAIL=recipient@gmail.com
```

> ⚠️ Never commit your `.env` file. It is already in `.gitignore`.

### 4. Set your target price and product URL

Open `main.py` and update:
```python
URL = "amazon_product_url"
BUY_PRICE = 100  # Your target price in CAD
```

### 5. Run the tracker
```bash
python main.py
```

---

## 🔑 Gmail App Password

Gmail requires an **App Password** instead of your regular password.

1. Go to your Google Account → **Security**
2. Enable **2-Step Verification**
3. Go to **App Passwords** → generate one for Mail
4. Use that 16-character password in your `.env`

---

## 📁 Project Structure

```
Amazon_Price_Tracker/
├── main.py
├── .env           
├── .env.example   
├── .gitignore    
└── README.md       
```

---

## 💡 How It Works

1. Sends an HTTP request to the Amazon product page with a real browser `User-Agent` header
2. Parses the HTML response using BeautifulSoup to extract the **current price** and **product title**
3. Compares the current price against your `BUY_PRICE` threshold
4. If the price is below the threshold → connects to Gmail's SMTP server and fires an alert email

---


## 👨‍💻 Author

**Vraj Goswami** — [GitHub](https://github.com/VjLucy2021)

---
