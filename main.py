import os

LINE = "He went 100x long on a coin from a Telegram group, got liquidated before his coffee went cold, and still blames 'manipulation' instead of admitting he bought someone else's exit liquidity."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
