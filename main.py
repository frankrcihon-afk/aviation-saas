from fastapi import FastAPI
import feedparser
import yfinance as yf

app = FastAPI()

AIRLINES = {
    "delta": "DAL",
    "united": "UAL",
    "american": "AAL",
    "southwest": "LUV",
    "jetblue": "JBLU"
}

FAA_FEED = "https://news.google.com/rss/search?q=FAA&hl=en-US&gl=US&ceid=US:en"


@app.get("/")
def home():
    return {"status": "Aviation SaaS API running"}


@app.get("/news")
def news():
    feed = feedparser.parse("https://news.google.com/rss/search?q=aviation&hl=en-US&gl=US&ceid=US:en")
    return {"items": [e.title for e in feed.entries[:15]]}


@app.get("/faa")
def faa():
    feed = feedparser.parse(FAA_FEED)
    return {"alerts": [e.title for e in feed.entries[:10]]}


@app.get("/airline/{name}")
def airline(name: str):
    ticker = AIRLINES.get(name.lower(), "DAL")
    stock = yf.Ticker(ticker)

    price = stock.info.get("regularMarketPrice", 0)
    change = stock.info.get("regularMarketChangePercent", 0)

    return {
        "airline": name,
        "ticker": ticker,
        "price": price,
        "change": change
    }
