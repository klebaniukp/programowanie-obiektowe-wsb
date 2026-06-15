from abc import ABC, abstractmethod

EXCHANGE_RATES: dict[str, float] = {
    "PLN": 1.0,
    "EUR": 4.20,
    "USD": 3.60,
}


class Currency(ABC):
    """Abstract base class representing a monetary amount in a specific currency.

    Subclasses must implement the `symbol` property. Direct instantiation
    of Currency is not allowed — use PLN, EUR, USD, etc.

    Attributes:
        amount: The monetary amount (non-negative float).
    """

    def __init__(self, amount: float) -> None:
        """Initialize currency with a non-negative amount.

        Args:
            amount: The monetary amount. Must be >= 0.

        Raises:
            ValueError: If amount is negative.
        """
        self.amount = amount  # goes through the setter for validation

    @property
    def amount(self) -> float:
        """The monetary amount."""
        return self._amount

    @amount.setter
    def amount(self, value: float) -> None:
        """Set the monetary amount.

        Args:
            value: The new amount. Must be >= 0.

        Raises:
            ValueError: If value is negative.
        """
        if value < 0:
            raise ValueError(f"Amount cannot be negative, got {value}")
        self._amount = value

    @property
    @abstractmethod
    def symbol(self) -> str:
        """The ISO currency symbol, e.g. 'PLN', 'EUR', 'USD'.

        Every subclass must implement this property.
        """

    def __str__(self) -> str:
        """Return a human-readable string representation of the currency.

        Formats the amount to two decimal places followed by the currency
        symbol, matching standard monetary notation (e.g. '150.50 PLN').

        Returns:
            A string in the format '<amount> <symbol>', e.g. '150.50 PLN'.
        """
        return f"{self._amount:.2f} {self.symbol}"

    def __repr__(self) -> str:
        """Return an unambiguous developer-facing representation.

        The output is a valid Python expression that can recreate the object
        via eval(), following the official __repr__ convention.

        Returns:
            A string in the format '<ClassName>(<amount>)', e.g. 'PLN(150.5)'.
        """
        return f"{type(self).__name__}({self._amount})"

    def __add__(self, other: object) -> "Currency":
        """Add two Currency objects, with automatic cross-currency conversion.

        If both operands are the same currency type, amounts are summed
        directly. If they differ, the right-hand operand is converted to
        the left-hand currency using EXCHANGE_RATES before summing.
        The result is always a new object of the left-hand currency type.

        If other is not a Currency instance, NotImplemented is returned
        (not raised) — this is a signal to Python to try the right-hand
        operand's __radd__ instead.

        Args:
            other: The value to add. Should be a Currency instance.

        Returns:
            A new Currency of the same type as self containing the total.
        """
        if not isinstance(other, Currency):
            return NotImplemented
        converted = other.convert_to(self.symbol)
        return type(self)(self._amount + converted)

    def __radd__(self, other: object) -> "Currency":
        """Enable use of the built-in sum() function with Currency objects.

        sum() starts by computing 0 + first_element, which calls
        int.__add__(0, currency) — that fails, so Python falls back to
        currency.__radd__(0). Treating 0 as the additive identity lets
        sum() work without needing an explicit start value.

        Args:
            other: The left-hand operand. Treated as identity when equal to 0.

        Returns:
            self if other == 0, otherwise NotImplemented.
        """
        if other == 0:
            return self
        return NotImplemented

    def convert_to(self, target_symbol: str) -> float:
        """Convert this amount to another currency and return the resulting amount.

        Conversion goes through PLN as the base currency:
        source → PLN → target.

        Args:
            target_symbol: The ISO symbol of the target currency (e.g. 'EUR').

        Returns:
            The converted amount as a float.

        Raises:
            KeyError: If either currency symbol is not in EXCHANGE_RATES.
        """
        amount_in_pln = self._amount * EXCHANGE_RATES[self.symbol]
        return amount_in_pln / EXCHANGE_RATES[target_symbol]


class PLN(Currency):
    """Polish Zloty (PLN).

    Concrete implementation of Currency for the Polish national currency.
    Exchange rate is the base: 1 PLN = 1.0 in EXCHANGE_RATES.
    """

    @property
    def symbol(self) -> str:
        """Return the ISO 4217 currency code for Polish Zloty.

        Returns:
            The string 'PLN'.
        """
        return "PLN"


class EUR(Currency):
    """Euro (EUR).

    Concrete implementation of Currency for the Eurozone currency.
    """

    @property
    def symbol(self) -> str:
        """Return the ISO 4217 currency code for Euro.

        Returns:
            The string 'EUR'.
        """
        return "EUR"


class USD(Currency):
    """US Dollar (USD).

    Concrete implementation of Currency for the United States dollar.
    """

    @property
    def symbol(self) -> str:
        """Return the ISO 4217 currency code for US Dollar.

        Returns:
            The string 'USD'.
        """
        return "USD"
