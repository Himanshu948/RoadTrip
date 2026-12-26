"""Estimate fuel costs for one trip. All prices are in Indian rupees."""

import argparse
import math


def estimate(distance, mileage, price, people):
    """Return litres needed, total cost and each person's share."""
    if not all(math.isfinite(n) and n > 0 for n in (distance, mileage, price)):
        raise ValueError("Distance, mileage and fuel price must be positive.")
    if isinstance(people, bool) or not isinstance(people, int) or people < 1:
        raise ValueError("Enter a whole number of travellers greater than zero.")
    litres = distance / mileage
    total = litres * price
    return litres, total, total / people


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--distance", type=float, default=360, help="Kilometres")
    parser.add_argument("--mileage", type=float, default=18, help="Kilometres per litre")
    parser.add_argument("--price", type=float, default=102, help="Rupees per litre")
    parser.add_argument("--people", type=int, default=4, help="Number of travellers")
    args = parser.parse_args()
    try:
        litres, total, share = estimate(args.distance, args.mileage, args.price, args.people)
    except ValueError as error:
        parser.error(str(error))
    print(f"Fuel needed: {litres:.2f} L")
    print(f"Total cost: INR {total:,.2f}")
    print(f"Per person: INR {share:,.2f}")


if __name__ == "__main__":
    main()
