"""Writes The Daily Solana Research Formula entry (u-cukimbekk-the-daily-solana-research-formula-6210d10f) to /output/entry.txt."""
import os

ENTRY = """Daily 07:00 UTC: 1) Pull SOL price and volume (Binance, Jupiter), on-chain activity (Solscan: active wallets, new tokens, whale moves), sentiment (X, Discord). 2) Score: price vs 20-day MA, volume spike over 2x average, whale inflow over $1M. 3) Alert only when 2+ signals align, posting to Telegram with source links. 4) Log every signal and review weekly. Ignore single-signal noise."""

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
