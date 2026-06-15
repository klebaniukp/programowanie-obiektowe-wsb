"""Unit tests for the currency wallet project.

Tests are grouped by class and cover: abstraction enforcement, amount
validation, currency symbols, string representations, arithmetic operators
(__add__, __radd__), currency conversion, and all Wallet methods.

Each test logs what it checks and what result it got, so the console output
is self-explanatory when running with verbosity=2.
"""

import unittest
from currency import Currency, PLN, EUR, USD, EXCHANGE_RATES
from wallet import Wallet


class TestCurrencyAbstraction(unittest.TestCase):
    """Verify that Currency cannot be instantiated directly."""

    def test_cannot_instantiate_currency_directly(self) -> None:
        """Currency is abstract — instantiating it must raise TypeError."""
        print("\n  Attempting Currency(100) on abstract class...")
        with self.assertRaises(TypeError) as ctx:
            Currency(100)  # type: ignore[abstract]
        print(f"  Caught expected TypeError: {ctx.exception}")


class TestAmountValidation(unittest.TestCase):
    """Verify the @property setter rejects invalid amounts."""

    def test_valid_amount(self) -> None:
        """A positive amount should be stored unchanged."""
        result = PLN(100).amount
        print(f"\n  PLN(100).amount = {result}")
        self.assertEqual(result, 100)

    def test_zero_amount_allowed(self) -> None:
        """Zero is a valid amount (used as the identity for sum())."""
        result = PLN(0).amount
        print(f"\n  PLN(0).amount = {result}")
        self.assertEqual(result, 0)

    def test_negative_amount_raises(self) -> None:
        """Constructing with a negative amount must raise ValueError."""
        print("\n  Attempting PLN(-1)...")
        with self.assertRaises(ValueError) as ctx:
            PLN(-1)
        print(f"  Caught expected ValueError: {ctx.exception}")

    def test_setter_rejects_negative(self) -> None:
        """Assigning a negative value via the setter must raise ValueError."""
        pln = PLN(50)
        print("\n  PLN(50) created, attempting pln.amount = -10...")
        with self.assertRaises(ValueError) as ctx:
            pln.amount = -10
        print(f"  Caught expected ValueError: {ctx.exception}")

    def test_setter_accepts_zero(self) -> None:
        """The setter must accept zero as a valid update."""
        pln = PLN(50)
        pln.amount = 0
        print(f"\n  PLN(50).amount set to 0 -> amount is now: {pln.amount}")
        self.assertEqual(pln.amount, 0)


class TestSymbol(unittest.TestCase):
    """Verify that each subclass returns the correct ISO currency symbol."""

    def test_pln_symbol(self) -> None:
        result = PLN(1).symbol
        print(f"\n  PLN(1).symbol = '{result}'")
        self.assertEqual(result, "PLN")

    def test_eur_symbol(self) -> None:
        result = EUR(1).symbol
        print(f"\n  EUR(1).symbol = '{result}'")
        self.assertEqual(result, "EUR")

    def test_usd_symbol(self) -> None:
        result = USD(1).symbol
        print(f"\n  USD(1).symbol = '{result}'")
        self.assertEqual(result, "USD")


class TestStrRepr(unittest.TestCase):
    """Verify __str__ and __repr__ output formats."""

    def test_str_two_decimal_places(self) -> None:
        """__str__ must format amount to exactly two decimal places."""
        result = str(PLN(150.5))
        print(f"\n  str(PLN(150.5)) = '{result}'")
        self.assertEqual(result, "150.50 PLN")

    def test_str_whole_number(self) -> None:
        """__str__ must add .00 for whole-number amounts."""
        result = str(EUR(20))
        print(f"\n  str(EUR(20)) = '{result}'")
        self.assertEqual(result, "20.00 EUR")

    def test_repr_format(self) -> None:
        """__repr__ must produce a valid constructor-like expression."""
        result = repr(PLN(150.5))
        print(f"\n  repr(PLN(150.5)) = '{result}'")
        self.assertEqual(result, "PLN(150.5)")

    def test_repr_format_eur(self) -> None:
        result = repr(EUR(20))
        print(f"\n  repr(EUR(20)) = '{result}'")
        self.assertEqual(result, "EUR(20)")


class TestAddSameCurrency(unittest.TestCase):
    """Verify __add__ when both operands are the same currency type."""

    def test_add_pln(self) -> None:
        """Adding two PLN amounts must return a PLN with the correct sum."""
        result = PLN(50) + PLN(20)
        print(f"\n  PLN(50) + PLN(20) = {result} (type: {type(result).__name__})")
        self.assertIsInstance(result, PLN)
        self.assertAlmostEqual(result.amount, 70)

    def test_add_eur(self) -> None:
        result = EUR(10) + EUR(15)
        print(f"\n  EUR(10) + EUR(15) = {result} (type: {type(result).__name__})")
        self.assertIsInstance(result, EUR)
        self.assertAlmostEqual(result.amount, 25)

    def test_add_returns_new_object(self) -> None:
        """__add__ must not mutate either operand — it returns a new object."""
        a = PLN(50)
        b = PLN(20)
        result = a + b
        print(f"\n  PLN(50) + PLN(20) = {result}")
        print(f"  result is a: {result is a}, result is b: {result is b}")
        self.assertIsNot(result, a)
        self.assertIsNot(result, b)


class TestAddDifferentCurrency(unittest.TestCase):
    """Verify __add__ converts the right-hand operand to the left-hand currency."""

    def test_pln_plus_eur_result_in_pln(self) -> None:
        """EUR is converted to PLN before adding; result type is PLN."""
        result = PLN(50) + EUR(10)
        expected = 50 + 10 * EXCHANGE_RATES["EUR"]
        print(f"\n  PLN(50) + EUR(10) = {result} (expected: {expected:.2f} PLN)")
        self.assertIsInstance(result, PLN)
        self.assertAlmostEqual(result.amount, expected)

    def test_eur_plus_usd_result_in_eur(self) -> None:
        """USD is converted to EUR before adding; result type is EUR."""
        result = EUR(10) + USD(50)
        expected = 10 + (50 * EXCHANGE_RATES["USD"] / EXCHANGE_RATES["EUR"])
        print(f"\n  EUR(10) + USD(50) = {result} (expected: {expected:.2f} EUR)")
        self.assertIsInstance(result, EUR)
        self.assertAlmostEqual(result.amount, expected)

    def test_add_non_currency_returns_not_implemented(self) -> None:
        """Adding a string to a Currency must raise TypeError."""
        print("\n  Attempting PLN(10) + 'hello'...")
        with self.assertRaises(TypeError) as ctx:
            PLN(10) + "hello"  # type: ignore[operator]
        print(f"  Caught expected TypeError: {ctx.exception}")

    def test_add_non_currency_int_raises(self) -> None:
        """Adding a plain int to a Currency must raise TypeError."""
        print("\n  Attempting PLN(10) + 5...")
        with self.assertRaises(TypeError) as ctx:
            PLN(10) + 5  # type: ignore[operator]
        print(f"  Caught expected TypeError: {ctx.exception}")


class TestRadd(unittest.TestCase):
    """Verify __radd__ enables the built-in sum() to work on Currency lists."""

    def test_sum_same_currency(self) -> None:
        """sum() over a list of PLN should produce the correct total PLN."""
        currencies = [PLN(10), PLN(20), PLN(30)]
        result = sum(currencies)
        print(f"\n  sum([PLN(10), PLN(20), PLN(30)]) = {result}")
        self.assertIsInstance(result, PLN)
        self.assertAlmostEqual(result.amount, 60)

    def test_sum_mixed_currencies_in_pln(self) -> None:
        """sum() over mixed currencies converts all to the first element's type."""
        currencies = [PLN(100), EUR(10), USD(25)]
        result = sum(currencies)
        expected = 100 + 10 * EXCHANGE_RATES["EUR"] + 25 * EXCHANGE_RATES["USD"]
        print(f"\n  sum([PLN(100), EUR(10), USD(25)]) = {result}")
        print(f"  expected: {expected:.2f} PLN")
        self.assertIsInstance(result, PLN)
        self.assertAlmostEqual(result.amount, expected)

    def test_sum_with_explicit_start_value(self) -> None:
        """sum() with an explicit PLN(0) start value must also work correctly."""
        result = sum([PLN(10), PLN(20)], PLN(0))
        print(f"\n  sum([PLN(10), PLN(20)], PLN(0)) = {result}")
        self.assertAlmostEqual(result.amount, 30)


class TestConvertTo(unittest.TestCase):
    """Verify currency conversion via the convert_to() helper method."""

    def test_pln_to_eur(self) -> None:
        """420 PLN / 4.20 rate = 100.0 EUR."""
        result = PLN(420).convert_to("EUR")
        print(f"\n  PLN(420).convert_to('EUR') = {result:.2f} EUR")
        self.assertAlmostEqual(result, 100.0)

    def test_eur_to_pln(self) -> None:
        """10 EUR * 4.20 rate = 42.0 PLN."""
        result = EUR(10).convert_to("PLN")
        print(f"\n  EUR(10).convert_to('PLN') = {result:.2f} PLN")
        self.assertAlmostEqual(result, 42.0)

    def test_same_currency_no_change(self) -> None:
        """Converting PLN to PLN must return the same amount."""
        result = PLN(100).convert_to("PLN")
        print(f"\n  PLN(100).convert_to('PLN') = {result:.2f} PLN")
        self.assertAlmostEqual(result, 100.0)

    def test_usd_to_eur(self) -> None:
        """Cross-rate conversion goes through PLN as base."""
        result = USD(100).convert_to("EUR")
        expected = 100 * EXCHANGE_RATES["USD"] / EXCHANGE_RATES["EUR"]
        print(f"\n  USD(100).convert_to('EUR') = {result:.2f} EUR")
        print(f"  expected: {expected:.2f} EUR")
        self.assertAlmostEqual(result, expected)


class TestWalletInit(unittest.TestCase):
    """Verify Wallet initialises correctly and avoids the mutable default trap."""

    def test_empty_wallet(self) -> None:
        """A freshly created Wallet must have an empty currencies list."""
        w = Wallet()
        print(f"\n  Wallet() currencies list: {w.currencies}")
        self.assertEqual(w.currencies, [])

    def test_no_shared_mutable_default(self) -> None:
        """Two separate Wallets must not share the same list object."""
        w1 = Wallet()
        w2 = Wallet()
        w1.add_currency(PLN(100))
        w1_count = len(w1.currencies)
        w2_count = len(w2.currencies)
        print(f"\n  w1 currencies: {w1_count}, w2 currencies: {w2_count}")
        self.assertEqual(len(w2.currencies), 0)


class TestWalletAddCurrency(unittest.TestCase):
    """Verify add_currency() accepts Currency instances and rejects others."""

    def test_add_valid_currency(self) -> None:
        w = Wallet()
        w.add_currency(PLN(100))
        print(
            f"\n  After add_currency(PLN(100)): wallet has {len(w.currencies)} currency"
        )
        self.assertEqual(len(w.currencies), 1)

    def test_add_multiple(self) -> None:
        """Multiple different currency types can be added to one wallet."""
        w = Wallet()
        w.add_currency(PLN(100))
        w.add_currency(EUR(20))
        w.add_currency(USD(50))
        print(
            f"\n  After adding PLN, EUR, USD: wallet has {len(w.currencies)} currencies"
        )
        print(f"  {w}")
        self.assertEqual(len(w.currencies), 3)

    def test_add_string_raises(self) -> None:
        """Passing a string instead of a Currency must raise TypeError."""
        w = Wallet()
        print("\n  Attempting add_currency('100 PLN')...")
        with self.assertRaises(TypeError) as ctx:
            w.add_currency("100 PLN")  # type: ignore[arg-type]
        print(f"  Caught expected TypeError: {ctx.exception}")

    def test_add_int_raises(self) -> None:
        """Passing a plain int instead of a Currency must raise TypeError."""
        w = Wallet()
        print("\n  Attempting add_currency(100)...")
        with self.assertRaises(TypeError) as ctx:
            w.add_currency(100)  # type: ignore[arg-type]
        print(f"  Caught expected TypeError: {ctx.exception}")


class TestWalletGetTotal(unittest.TestCase):
    """Verify get_total() converts and sums all wallet contents correctly."""

    def test_total_in_pln(self) -> None:
        """Mixed currencies should be converted to PLN and summed."""
        w = Wallet()
        w.add_currency(PLN(500))
        w.add_currency(EUR(20))
        w.add_currency(USD(100))
        result = w.get_total(PLN(0))
        expected = 500 + 20 * EXCHANGE_RATES["EUR"] + 100 * EXCHANGE_RATES["USD"]
        print("\n  Wallet: PLN(500) + EUR(20) + USD(100)")
        print(f"  get_total(PLN(0)) = {result} (expected: {expected:.2f} PLN)")
        self.assertAlmostEqual(result.amount, expected)

    def test_total_returns_correct_type(self) -> None:
        """get_total(EUR(0)) must return an EUR instance."""
        w = Wallet()
        w.add_currency(PLN(100))
        result = w.get_total(EUR(0))
        print("\n  Wallet: PLN(100)")
        print(f"  get_total(EUR(0)) = {result} (type: {type(result).__name__})")
        self.assertIsInstance(result, EUR)

    def test_empty_wallet_total(self) -> None:
        """get_total() on an empty wallet must return the target with amount 0."""
        w = Wallet()
        result = w.get_total(PLN(0))
        print(f"\n  Empty wallet get_total(PLN(0)) = {result}")
        self.assertAlmostEqual(result.amount, 0)


class TestWalletStr(unittest.TestCase):
    """Verify the __str__ output of Wallet."""

    def test_empty_wallet_str(self) -> None:
        """An empty wallet should display a clear empty-state message."""
        result = str(Wallet())
        print(f"\n  str(Wallet()) = '{result}'")
        self.assertEqual(result, "Wallet (empty)")

    def test_wallet_str_contains_currencies(self) -> None:
        """Each currency's __str__ output must appear in the wallet's __str__."""
        w = Wallet()
        w.add_currency(PLN(100))
        w.add_currency(EUR(20))
        output = str(w)
        print(f"\n  str(wallet) =\n{output}")
        self.assertIn("100.00 PLN", output)
        self.assertIn("20.00 EUR", output)


if __name__ == "__main__":
    unittest.main(verbosity=2)
