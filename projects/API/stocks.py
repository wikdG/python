import os
import requests

ALPHA_URL = "https://www.alphavantage.co/query"
NEWS_URL = "https://newsapi.org/v2/everything"

STOCK_API_KEY = os.getenv("STOCK_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")

SYMBOL = "FRMI"
COMPANY_QUERY = "Fermi Inc."
THRESHOLD = 5.0


def require_env(name: str) -> str:
    val = os.getenv(name)
    if not val:
        raise RuntimeError(f"Missing {name} environment variable")
    return val


def latest_two_closes(ts_daily: dict) -> tuple[str, float, str, float]:
    dates = sorted(ts_daily.keys(), reverse=True)
    d0, d1 = dates[0], dates[1]
    c0 = float(ts_daily[d0]["4. close"])
    c1 = float(ts_daily[d1]["4. close"])
    return d0, c0, d1, c1


def pct_change(new: float, old: float) -> float:
    return (new / old - 1) * 100


def main() -> None:
    require_env("STOCK_API_KEY")
    require_env("NEWS_API_KEY")

    stock_params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": SYMBOL,
        "apikey": STOCK_API_KEY,
        "outputsize": "compact",  
    }

    stock_data = requests.get(ALPHA_URL, params=stock_params, timeout=30).json()
    ts = stock_data.get("Time Series (Daily)")
    if not ts:
        # { "Note": ... } or { "Error Message": ... } on failures/rate limits.
        raise RuntimeError(f"Unexpected Alpha Vantage response: {stock_data}")

    d0, c0, d1, c1 = latest_two_closes(ts)
    change = pct_change(c0, c1)
    arrow = "🔺" if change > 0 else "🔻" if change < 0 else "🔸"
    print(f"{SYMBOL}: {d1}→{d0} {change:.2f}% {arrow}")

    if abs(change) > THRESHOLD:
        print("5%")

    news_params = {
        "q": COMPANY_QUERY,
        "sortBy": "publishedAt",  
        "pageSize": 5,            
        "language": "en",         
    }
    headers = {"X-Api-Key": NEWS_API_KEY}  # supported alternative to apiKey param :contentReference[oaicite:9]{index=9}

    news_data = requests.get(NEWS_URL, params=news_params, headers=headers, timeout=30).json()
    articles = news_data.get("articles", [])[:10]

    for a in articles:
        print("-", a.get("title", ""))
        print(" ", a.get("url", "\n\n"))


if __name__ == "__main__":
    main()

