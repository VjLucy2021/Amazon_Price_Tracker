import requests
from bs4 import BeautifulSoup
import smtplib
from dotenv import load_dotenv
import os

load_dotenv()

EMAIL=os.getenv("FROM_EMAIL")
PASSWORD=os.getenv("PASSWORD")

header = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
        "Accept-Language":"en-US,en;q=0.5"
}

URL = "https://www.amazon.com/dp/B075CYMYK6?ref_=cm_sw_r_cp_ud_ct_FM9M699VKHTT47YD50Q6&th=1"
response = requests.get(URL, headers=header)
webpage = response.text
soup = BeautifulSoup(webpage, "html.parser")


price = soup.find(class_ = "a-offscreen").get_text().strip()
Actual_price = float(price.split("CAD")[1])
print(Actual_price)

# Product title:
title  = soup.find(id = "productTitle").get_text().strip()
print(title)

BUY_PRICE = 100



if Actual_price < BUY_PRICE:
    message = f"{title} is on sale for {Actual_price}!"

    with smtplib.SMTP("smtp.gmail.com",587) as server:
        server.starttls()
        server.login(EMAIL, PASSWORD)
        server.sendmail(
            from_addr=EMAIL,
            to_addrs=os.getenv("TO_EMAIL"),
            msg= f"Subject: Amazon Price Alert \n\n{message}".encode("utf-8")
        )



