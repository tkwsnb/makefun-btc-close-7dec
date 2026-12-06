from pathlib import Path

PRICE_CALL = "$46,350 at the Binance BTC/USDT daily close on 7 December 2026"
REASONING = (
    "after the sharp selloff to $46,200, dip buyers step in on thin weekend "
    "liquidity, and no macro print lands before Monday to push it lower."
)
ENTRY = ": ".join((PRICE_CALL, REASONING))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
