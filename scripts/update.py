"""Fetch latest quotes for the 25 portfolio stocks + SPY and write data.json."""
import json
from datetime import datetime, timezone

import yfinance as yf

TICKERS = ["ERIE", "WYNN", "FIX", "TTWO", "SNPS", "DVN", "AVGO", "FLEX", "ANET", "NVDA",
           "SW", "MPWR", "VST", "DAL", "UAL", "AMZN", "SPGI", "MSFT", "SATS", "TRMB",
           "DXCM", "CRH", "WST", "CDNS", "TRGP",
           # short ideas
           "LEN", "HPQ", "PSKY", "WRB", "TROW", "FAST", "AFL", "ED", "FDS", "MRNA"]


def quote(sym):
    try:
        fi = yf.Ticker(sym).fast_info
        price, prev = float(fi["last_price"]), float(fi["previous_close"])
        if price > 0 and prev > 0:
            return {"price": round(price, 2), "chg": round(price / prev - 1, 6)}
    except Exception as e:  # keep going if one symbol fails
        print(f"{sym}: {e}")
    return None


def main():
    try:
        with open("data.json") as f:
            old = json.load(f)
    except Exception:
        old = {"quotes": {}}
    quotes = {}
    for t in TICKERS:
        q = quote(t)
        quotes[t] = q or old.get("quotes", {}).get(t)  # fall back to last good quote
    spy = quote("SPY") or old.get("spy")
    data = {"updated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "spy": spy, "quotes": {k: v for k, v in quotes.items() if v}}
    with open("data.json", "w") as f:
        json.dump(data, f, indent=1)
    print(f"wrote {len(data['quotes'])} quotes, SPY={spy}")


if __name__ == "__main__":
    main()
