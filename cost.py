import argparse

SECONDS_PER_HOUR = 3600
MILLION = 1_000_000


def cost(tps, watts, price):
    """Args:
        tps: output tokens per second.
        watts: power of the whole computer while it writes.
        price: price of one kilowatt hour.

    Returns:
        Hours, kilowatt hours and electricity cost of one million tokens.
    """
    hours = MILLION / tps / SECONDS_PER_HOUR
    energy = hours * watts / 1000
    return hours, energy, energy * price


def main():
    parser = argparse.ArgumentParser(description="What one million local tokens cost.")
    for name in ("tps", "watts", "price"):
        parser.add_argument(f"--{name}", type=float, required=True)
    hours, energy, money = cost(**vars(parser.parse_args()))
    print(f"1,000,000 tokens: {hours:.1f} h, {energy:.2f} kWh, {money:.2f} for electricity")


if __name__ == "__main__":
    main()
