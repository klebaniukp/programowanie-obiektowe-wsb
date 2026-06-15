# Python version 3.14

# Portfel Walutowy

Projekt zaliczeniowy z Programowania Obiektowego — obiektowy system zarządzania portfelem walutowym.

## Wymagania

- Python 3.14+
- [uv](https://docs.astral.sh/uv/) — menedżer pakietów i środowisk wirtualnych

## Uruchomienie

```bash
uv run python main.py
```

## Narzędzia deweloperskie

Projekt używa [ruff](https://docs.astral.sh/ruff/) jako lintera (PEP 8).

```bash
uv run ruff check .
uv run ruff format .
```

## Struktura projektu

```
currency.py   # Abstrakcyjna klasa Currency + klasy pochodne (PLN, EUR, USD)
wallet.py     # Klasa Wallet
main.py       # Skrypt demonstracyjny
```
