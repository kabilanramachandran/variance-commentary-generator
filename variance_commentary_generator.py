#!/usr/bin/env python3
"""Budget Variance Commentary Generator (Rule-Based Drafting Sample)

SAMPLE / SYNTHETIC PORTFOLIO PROJECT — all data is invented for demonstration.
No real clients, employers, transactions or results are represented.

Author: Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
Run:    python variance_commentary_generator.py
Output: outputs/results.md and outputs/summary.csv
"""
import math
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "sample_data.csv"


def load_data() -> pd.DataFrame:
    """Load the synthetic sample dataset shipped with this project."""
    return pd.read_csv(DATA_FILE)


def write_outputs(metrics: dict, summary: pd.DataFrame, notes: list) -> None:
    out = BASE / "outputs"
    out.mkdir(exist_ok=True)
    lines = ["# Results — Budget Variance Commentary Generator (Rule-Based Drafting Sample)", "",
             "> SAMPLE / SYNTHETIC DATA — computed by running the code on the",
             "> invented dataset in `data/sample_data.csv`. Not real company results.", "",
             "## Headline metrics", ""]
    for key, value in metrics.items():
        lines.append(f"- **{key}:** {value}")
    lines += ["", "## Interpretation", ""] + [f"- {n}" if not n.startswith("-") else n for n in notes]
    lines += ["", "Full detail: `outputs/summary.csv`.", ""]
    (out / "results.md").write_text("\n".join(lines), encoding="utf-8")
    summary.to_csv(out / "summary.csv", index=False)
    for key, value in metrics.items():
        print(f"{key}: {value}")


def analyse_variance_commentary_generator():
    df = load_data()

    df["variance_aed"] = df["actual_aed"] - df["budget_aed"]
    df["variance_pct"] = df["variance_aed"] / df["budget_aed"] * 100
    df["rag"] = df["variance_pct"].apply(lambda v: "RED" if abs(v) >= 10 else ("AMBER" if abs(v) >= 5 else "GREEN"))
    df = df.sort_values("variance_pct")
    worst = df.iloc[0]; best = df.iloc[-1]
    metrics = {
        "Lines reviewed": int(len(df)),
        "Total budget (AED)": round(float(df["budget_aed"].sum()), 2),
        "Total actual (AED)": round(float(df["actual_aed"].sum()), 2),
        "Total variance (AED)": round(float(df["variance_aed"].sum()), 2),
        "Total variance %": round(float(df["variance_aed"].sum() / df["budget_aed"].sum() * 100), 2),
        "RED lines (|variance| >= 10%)": int((df["rag"] == "RED").sum()),
        "AMBER lines (5-10%)": int((df["rag"] == "AMBER").sum()),
        "Largest adverse line": str(worst["pnl_line"]),
        "Largest adverse variance %": round(float(worst["variance_pct"]), 2),
        "Largest favourable line": str(best["pnl_line"]),
        "Largest favourable variance %": round(float(best["variance_pct"]), 2),
    }
    summary = df[["pnl_line", "budget_aed", "actual_aed", "variance_aed", "variance_pct", "rag"]].round(2)
    notes = ["Auto-generated commentary (sample wording, human review required before reporting):"]
    for _, r in df.reindex(df["variance_pct"].abs().sort_values(ascending=False).index).head(4).iterrows():
        direction = "above" if r["variance_aed"] > 0 else "below"
        notes.append(f"- {r['pnl_line']}: actual AED {r['actual_aed']:,.0f} vs budget AED {r['budget_aed']:,.0f} "
                     f"({r['variance_pct']:+.1f}%, {direction} budget, {r['rag']}). Owner to confirm driver: price, volume, timing or one-off.")
    notes.append("RAG thresholds: GREEN <5%, AMBER 5-10%, RED >=10% absolute variance.")

    return metrics, summary, notes


if __name__ == "__main__":
    _metrics, _summary, _notes = analyse_variance_commentary_generator()
    write_outputs(_metrics, _summary, _notes)
