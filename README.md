# Sentiment 25 Portfolios

Ten portfolios built from the same 25 top-rated S&P 500 stocks, with live prices and a live S&P 500 (SPY) benchmark.

## How it refreshes
- `.github/workflows/update-prices.yml` runs every 15 minutes on US market days, runs `scripts/update.py` (Yahoo Finance via `yfinance`, no API key), and commits `data.json`.
- `index.html` re-reads `data.json` every 15 minutes, so an open tab keeps updating.

## Deploy on GitHub Pages (free, ~5 minutes)
1. Create a new **public** repo on GitHub (e.g. `sentiment25`).
2. Upload everything in this folder, including the hidden `.github` folder. (Easiest: on the repo page, "Add file → Upload files" and drag the folder contents in, or use `git push`.)
3. **Settings → Pages →** Source: "Deploy from a branch", Branch: `main`, folder `/ (root)` → Save.
4. **Actions** tab → enable workflows if asked → open "Update prices" → **Run workflow** once to fill `data.json` right away.
5. Your site is live at `https://<your-username>.github.io/sentiment25/`.

Works on Netlify / Vercel too, but only GitHub runs the 15-minute price job for free.

## Updating the stock list
Edit the ticker lists in both `scripts/update.py` (`TICKERS`, which also holds the 10 short ideas) and `index.html` (the `S` array for the 25-stock universe, `SH` for shorts).
