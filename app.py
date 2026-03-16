from flask import Flask
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

def yahoo_search(keyword):

    url = f"https://auctions.yahoo.co.jp/search/search?p={keyword}&fixed_price=1"

    headers = {
        "User-Agent":"Mozilla/5.0"
    }

    r = requests.get(url,headers=headers)

    soup = BeautifulSoup(r.text,"html.parser")

    items = soup.select("li.Product")

    data = []

    for item in items[:10]:

        try:

            title = item.select_one("h3").text.strip()

            price = item.select_one(".Product__priceValue").text
            price = int(price.replace("円","").replace(",",""))

            link = item.select_one("a")["href"]

            data.append({
                "title":title,
                "price":price,
                "url":link
            })

        except:
            pass

    return data


@app.route("/")
def home():

    keyword = "iphone 11"

    items = yahoo_search(keyword)

    html = "<h1>収益ランキング</h1>"

    for i in items:

        html += f"""
        <p>
        {i['title']} <br>
        価格 {i['price']}円 <br>
        <a href='{i['url']}'>商品を見る</a>
        </p>
        """

    return html


if __name__ == "__main__":
    app.run(host="0.0.0.0",port=10000)
