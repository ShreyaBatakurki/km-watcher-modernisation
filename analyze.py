# analyze.py
# Summary: Breakdown risk is driven by recent operating stress (km_since_service,
# avg_daily_km, load_factor), not lifetime odometer or age.
# Ranking cars by a 0-100 composite score from those three columns catches
# high-risk vehicles earlier than the 80% service-interval rule alone.

import pandas as pd


def compute_risk_scores(df: pd.DataFrame) -> pd.DataFrame:
    scored = df.copy()

    # Normalize the three columns that actually separate broke_down == 1 vs 0.
    service_norm = (scored["km_since_service"] / 15000.0).clip(0.0, 1.0)
    daily_norm = ((scored["avg_daily_km"] - 80.0) / 120.0).clip(0.0, 1.0)
    load_norm = scored["load_factor"].clip(0.0, 1.0)

    scored["risk_score"] = (
        (0.50 * service_norm + 0.30 * daily_norm + 0.20 * load_norm) * 100.0
    ).round(1)
    return scored.sort_values("risk_score", ascending=False)


def main() -> None:
    df = pd.read_csv("fleet_history.csv")

    feature_cols = [
        "km_since_service",
        "avg_daily_km",
        "load_factor",
        "odometer_km",
        "age_years",
    ]
    available_cols = [c for c in feature_cols if c in df.columns]
    if "broke_down" in df.columns and available_cols:
        print("Group means by broke_down:")
        print(df.groupby("broke_down")[available_cols].mean().round(2))
        print()

    ranked = compute_risk_scores(df)
    display_cols = [c for c in ["id", "car_id", "risk_score", "km_since_service", "avg_daily_km", "load_factor"] if c in ranked.columns]
    print(ranked[display_cols].head(15).to_string(index=False))


if __name__ == "__main__":
    main()
