import os

ENTRY = """BTC ~$47,000 on Dec 7, bouncing off $42,000 (Dec 4) / $40,833 (Dec 5) flush lows after -38% from $75,868 (Nov 7). This is short-covering, not accumulation: US spot ETFs shed ~$4.2B over 10 straight sessions since Nov 17 (November record $6.2B out; IBIT -$398M Dec 1); 19,900 BTC net hit exchanges Dec 1, a 5th deposit day. Overhead supply: ~$53,000 realised price. Dec 9 FOMC: ~85% priced for +25bp to 4.00-4.25%, new dot plot. Fear 11, issuance just 450 BTC/day post-halving, and US tax-loss selling fades by late Dec: the $41k floor holds, relief stalls under $53,000. Christmas Day 2026 call: $48,500 (range $44,000-$52,000, 55% confidence). Falsifiers: daily close <$40,800 opens $36,000; two >$300M ETF inflow days or a dovish Dec 9 dot plot squeezes through $53,000 to $57,000."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
