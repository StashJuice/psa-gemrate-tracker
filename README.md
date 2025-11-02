# PSA Gem Rate Tracker

Pulls grading populations from GemRate's set endpoints and computes gem rates for recent Pokémon TCG sets.

> **Gem Rate % = PSA 10 count / Total graded × 100**

## Quick Start

```bash
# 1) Create a virtual env (optional)
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 2) Install deps
pip install -r requirements.txt

# 3) Run for default sets (151, Paradox Rift, Obsidian Flames, Temporal Forces)
python main.py

# Or choose sets explicitly by slug:
python main.py --sets pokemon-151 paradox-rift obsidian-flames temporal-forces --top 25

# Save to a specific CSV path
python main.py --csv output/gem_rates.csv

# Only top N across all sets
python main.py --top 50
```

## Notes

- Uses semi-public JSON endpoints on gemrate.com. Endpoints may change.
- If a set returns no data or structure differs, the script skips that set gracefully.
- Add your own set slugs in `sets.py` or pass via `--sets`.
- You can merge with price data later (PriceCharting/eBay API) by joining on `card_name` and `set_slug`.
