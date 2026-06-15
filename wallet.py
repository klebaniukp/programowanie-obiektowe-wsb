from currency import Currency


class Wallet:
    """A container for multiple Currency objects.

    Stores currencies in a list, allowing multiple entries of the same
    currency type. Use add_currency() to add and get_total() to sum
    everything into a target currency.

    Attributes:
        currencies: List of Currency instances held in the wallet.
    """

    def __init__(self, currencies: list[Currency] | None = None) -> None:
        """Initialize the wallet, optionally with an existing list of currencies.

        Args:
            currencies: Optional initial list of Currency instances.
        """
        self.currencies = currencies if currencies is not None else []

    def add_currency(self, currency: Currency) -> None:
        """Add a Currency instance to the wallet.

        Args:
            currency: A Currency instance (PLN, EUR, USD, etc.).

        Raises:
            TypeError: If currency is not a Currency instance.
        """
        if not isinstance(currency, Currency):
            raise TypeError(
                f"Expected a Currency instance, got {type(currency).__name__}"
            )
        self.currencies.append(currency)

    def get_total(self, target: Currency) -> Currency:
        """Return the total value of the wallet converted to the target currency.

        Uses __add__ and __radd__ under the hood, so cross-currency
        conversion is handled automatically.

        Args:
            target: A zero-amount Currency instance defining the output currency
                    (e.g. PLN(0) to get the total in PLN).

        Returns:
            A new Currency instance of the same type as target with the total.
        """
        return sum(self.currencies, target)

    def __str__(self) -> str:
        """Return a readable listing of all currencies in the wallet."""
        if not self.currencies:
            return "Wallet (empty)"
        lines = "\n".join(str(c) for c in self.currencies)
        return f"Wallet:\n{lines}"
