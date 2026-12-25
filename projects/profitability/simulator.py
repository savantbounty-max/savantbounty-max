"""Compare monthly prices for a single product. Amounts use one currency."""
import argparse


def cents(value):
    """Parse nonnegative amounts with at most two fractional digits."""
    whole, _, fraction = str(value).partition(".")
    if not (whole.isdecimal() and len(fraction) <= 2
            and (not fraction or fraction.isdecimal())
            and str(value).count(".") <= 1):
        raise ValueError("Use nonnegative amounts such as 150 or 150.25")
    return int(whole) * 100 + int(fraction.ljust(2, "0"))


def units_needed(margin, required):
    """Minimum whole units to cover a nonnegative amount in minor units."""
    if required == 0:
        return 0
    if margin <= 0:
        return None
    return (required + margin - 1) // margin


def scenario(price, variable, fixed, units):
    """Return unit contribution, break-even volume and profit. Money in cents."""
    if any(type(x) is not int or x < 0 for x in (price, variable, fixed, units)):
        raise ValueError("Money in cents and units must be nonnegative integers")
    margin = price - variable
    threshold = units_needed(margin, fixed)
    return margin, threshold, margin * units - fixed


def money(amount):
    whole, fraction = divmod(abs(amount), 100)
    sign = "-" if amount < 0 else ""
    return f"{sign}{whole:,}.{fraction:02d}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prices", nargs="+", default=["240", "250", "260"])
    parser.add_argument("--variable", default="150", help="cost per unit")
    parser.add_argument("--fixed", default="100000", help="monthly fixed costs")
    parser.add_argument("--units", type=int, default=1200, help="monthly volume")
    parser.add_argument("--target-profit", help="minimum monthly profit to cover")
    args = parser.parse_args()
    try:
        variable, fixed = cents(args.variable), cents(args.fixed)
        target = cents(args.target_profit) if args.target_profit is not None else None
        prices = [cents(value) for value in args.prices]
        print(f"Monthly units: {args.units} | Variable/unit: {money(variable)} | Fixed: {money(fixed)}")
        header = "Price | Contribution/unit | Break-even units | Monthly profit"
        if target is not None:
            header += f" | Units for profit >= {money(target)}"
        print(header)
        for price in prices:
            margin, threshold, profit = scenario(price, variable, fixed, args.units)
            level = "unreachable" if threshold is None else str(threshold)
            row = f"{money(price)} | {money(margin)} | {level} | {money(profit)}"
            if target is not None:
                needed = units_needed(margin, fixed + target)
                row += " | " + ("unreachable" if needed is None else str(needed))
            print(row)
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
