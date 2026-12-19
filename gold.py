#!/usr/bin/env python3
"""Gold price helper: compare spot, jewellery and recycling prices.

Prices are entered by hand (CNY per gram) so the tool never scrapes
anyone and never pretends a stale quote is live.
"""
import argparse


def report(spot: float, jewellery: float | None, recycling: float | None,
           target: float | None, grams: float) -> list[str]:
    lines = [f"Spot (Au9999): {spot:.2f} CNY/g"]
    if jewellery is not None:
        lines.append(
            f"Jewellery: {jewellery:.2f} CNY/g "
            f"(+{jewellery - spot:.2f} over spot, labour not included)"
        )
    if recycling is not None:
        lines.append(
            f"Recycling: {recycling:.2f} CNY/g "
            f"({recycling - spot:+.2f} vs spot)"
        )
        lines.append(f"{grams:g} g at recycling price = {recycling * grams:.2f} CNY")
    if target is not None:
        if spot >= target:
            lines.append(f"Target {target:.2f} reached: spot is {spot - target:.2f} above it.")
        else:
            lines.append(f"Target {target:.2f} not reached: {target - spot:.2f} CNY/g to go.")
    return lines


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--spot", type=float, required=True, help="spot price, CNY/g")
    p.add_argument("--jewellery", type=float, help="jewellery price, CNY/g")
    p.add_argument("--recycling", type=float, help="recycling price, CNY/g")
    p.add_argument("--target", type=float, help="your sell target, CNY/g")
    p.add_argument("--grams", type=float, default=10, help="grams you hold")
    a = p.parse_args()
    print("\n".join(report(a.spot, a.jewellery, a.recycling, a.target, a.grams)))


if __name__ == "__main__":
    main()
