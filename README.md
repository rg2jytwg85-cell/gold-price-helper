# gold-price-helper

A tiny command-line helper for comparing gold prices in CNY per gram:
spot (Au9999), jewellery-shop price, and recycling price, plus how far
the spot price is from a target you set yourself.

Prices are typed in by hand on purpose: no scraping, no stale quotes
dressed up as live data.

## Usage

```bash
python3 gold.py --spot 792.82 --jewellery 1111 --recycling 777 --target 850 --grams 10
```

## Tests

```bash
python3 -m pytest test_gold.py
```
