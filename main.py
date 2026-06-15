from currency import PLN, EUR, USD
from wallet import Wallet


def main() -> None:
    """Demonstrate all features of the currency wallet system.

    Covers: object creation, __str__ and __repr__, same-currency addition,
    cross-currency addition, Wallet usage, get_total() in multiple currencies,
    and validation error handling (ValueError, TypeError).
    """
    # --- 1. Create currency objects ---
    pln = PLN(500)
    eur = EUR(20)
    usd = USD(100)

    # --- 2. print() and repr() ---
    print("=== Currency objects ===")
    print(pln)
    print(eur)
    print(usd)
    print(repr(pln))
    print(repr(eur))
    print(repr(usd))

    # --- 3. Adding the same currency ---
    print("\n=== Adding same currency ===")
    print(PLN(200) + PLN(300))
    print(EUR(10) + EUR(15))

    # --- 4. Adding different currencies ---
    print("\n=== Adding different currencies ===")
    print(PLN(500) + EUR(20))  # result in PLN
    print(EUR(10) + USD(50))  # result in EUR

    # --- 5. Wallet: add currencies, display contents ---
    print("\n=== Wallet ===")
    wallet = Wallet()
    wallet.add_currency(PLN(500))
    wallet.add_currency(EUR(20))
    wallet.add_currency(USD(100))
    print(wallet)

    # --- 6. Total value in a chosen currency ---
    print("\n=== Total wallet value ===")
    print(f"In PLN: {wallet.get_total(PLN(0))}")
    print(f"In EUR: {wallet.get_total(EUR(0))}")
    print(f"In USD: {wallet.get_total(USD(0))}")

    # --- 7. Validation demos ---
    print("\n=== Validation ===")
    try:
        PLN(-50)
    except ValueError as e:
        print(f"PLN(-50) -> ValueError: {e}")

    try:
        wallet.add_currency("100 PLN")
    except TypeError as e:
        print(f"add_currency('100 PLN') -> TypeError: {e}")


if __name__ == "__main__":
    main()
