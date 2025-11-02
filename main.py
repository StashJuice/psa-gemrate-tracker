import argparse
import pandas as pd
from typing import List, Dict, Any
from gemrate_client import fetch_set
from sets import DEFAULT_SET_SLUGS

def compute_cards_df(set_slug: str) -> pd.DataFrame:
    data = fetch_set(set_slug)
    if not data or "cards" not in data:
        return pd.DataFrame(columns=[
            "set_slug", "card_name", "total", "psa10", "psa9", "psa8", "gem_rate"
        ])
    rows = []
    for card in data.get("cards", []):
        grades: Dict[str, int] = card.get("grades", {}) or {}
        total = sum(int(grades.get(str(g), 0) or 0) for g in range(1, 11))
        psa10 = int(grades.get("10", 0) or 0)
        psa9 = int(grades.get("9", 0) or 0)
        psa8 = int(grades.get("8", 0) or 0)
        gem_rate = (psa10 / total * 100) if total else 0.0
        rows.append({
            "set_slug": set_slug,
            "card_name": card.get("name", ""),
            "total": total,
            "psa10": psa10,
            "psa9": psa9,
            "psa8": psa8,
            "gem_rate": round(gem_rate, 2),
        })
    df = pd.DataFrame(rows)
    # Useful sort
    return df.sort_values(["gem_rate", "total"], ascending=[False, False]).reset_index(drop=True)

def run(set_slugs: List[str], top: int = 0, csv_path: str = "output/gem_rates.csv") -> pd.DataFrame:
    frames = []
    for slug in set_slugs:
        df = compute_cards_df(slug)
        if not df.empty:
            frames.append(df)
    if not frames:
        print("No data retrieved. Check your network or set slugs.")
        return pd.DataFrame()
    all_df = pd.concat(frames, ignore_index=True)
    # Drop obvious zero-total rows
    all_df = all_df[all_df["total"] > 0].copy()
    # Global sort (best gem rate, then larger sample size)
    all_df = all_df.sort_values(["gem_rate", "total"], ascending=[False, False]).reset_index(drop=True)
    if top and top > 0:
        all_df = all_df.head(top).copy()
    all_df.to_csv(csv_path, index=False)
    print(f"Saved {len(all_df)} rows -> {csv_path}")
    return all_df

def main():
    parser = argparse.ArgumentParser(description="Compute PSA Gem Rates from GemRate set endpoints.")
    parser.add_argument("--sets", nargs="*", help="Set slugs to include (space-separated). If omitted, uses DEFAULT_SET_SLUGS.")
    parser.add_argument("--top", type=int, default=0, help="Keep only top N rows across all sets (0 = keep all).")
    parser.add_argument("--csv", default="output/gem_rates.csv", help="Path to write CSV output.")
    args = parser.parse_args()

    set_slugs = args.sets if args.sets else DEFAULT_SET_SLUGS
    run(set_slugs, top=args.top, csv_path=args.csv)

if __name__ == "__main__":
    main()
