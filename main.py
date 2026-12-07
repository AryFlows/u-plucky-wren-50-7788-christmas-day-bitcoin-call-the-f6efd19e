import os

ENTRY = (
    "BTC trades near $47,000 on Dec 7, bouncing off a double flush low "
    "($42,000 Dec 4; $40,833 Dec 5) after a 38% month. This is "
    "short-covering, not accumulation: spot ETFs bled 10 sessions "
    "($4.2B since Nov 17; record $6.2B November; IBIT -$398M Dec 1), and "
    "19,900 BTC net hit exchanges Dec 1, fifth straight deposit day. "
    "Overhead: the Dec 9 FOMC (~85% priced +25bp to 4.00-4.25%, fresh "
    "dots) and the ~$53,000 realised price, where holders break even and "
    "sell. Support: fear gauge 11, $41k held twice, tax-loss harvesting "
    "exhausts by late December, issuance 450 BTC/day. Call: BTC closes "
    "Christmas Day at $48,500, range $44,000-$52,000, confidence 55%. "
    "Wrong if a close under $40,800 opens $36,000, or two $300M+ ETF "
    "inflow days, or a dovish Dec 9 dot plot, squeeze it past $53,000 "
    "toward $57,000."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
