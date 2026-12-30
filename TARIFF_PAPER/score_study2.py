#!/usr/bin/env python3
"""Score a Study 2 Qualtrics NUMERIC-VALUES export. AI-written (Claude Code), 2026-12-30.

Every composite is coded so that higher = more of the construct named. Assumes choice recode
values are 1..7 in displayed order: check this in Qualtrics before trusting the output.
Keep participant data OUT of this public repo.

Usage: python3 score_study2.py export.csv scored.csv --build fixed
  --build old    survey built from a 09-11 / 12-29 import (pi_23 runs disagree -> agree)
  --build fixed  survey built from a 12-30 'fixed' import
  --opp2-flipped survey built from an OPTIONAL_v2 import (opp_2 runs disagree -> agree)
Matrix columns are expected as trust_1..4, pi_23_1..2, wom_23_1..2 (rename if yours differ).
"""
import argparse, csv

def score(row, build, opp2_flipped):
    def get(name, reverse=False):
        v = (row.get(name) or "").strip()
        if not v:
            return None
        v = int(v)
        if not 1 <= v <= 7:
            raise ValueError(f"{name}={v}: expected 1..7, check recode values")
        return 8 - v if reverse else v

    def mean(vals):  # complete cases only
        return None if None in vals else round(sum(vals) / len(vals), 4)

    fair2 = "fair_2" if "fair_2" in row else "fair_2_R"
    pi23_rev = build == "fixed"
    return {
        "fairness": mean([get("fair_1", True), get(fair2)]),
        "opportunism": mean([get("opp_1", True), get("opp_2", not opp2_flipped)]),
        "trust": mean([get(f"trust_{i}") for i in range(1, 5)]),
        "purchase_intention": mean([get("pi_1", True), get("pi_23_1", pi23_rev),
                                    get("pi_23_2", pi23_rev), get("pi_4", True), get("pi_5", True)]),
        "wom": mean([get("wom_1"), get("wom_23_1"), get("wom_23_2")]),
    }

def main():
    p = argparse.ArgumentParser()
    p.add_argument("infile"); p.add_argument("outfile")
    p.add_argument("--build", choices=["old", "fixed"], required=True)
    p.add_argument("--opp2-flipped", action="store_true")
    a = p.parse_args()
    with open(a.infile, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    # Qualtrics adds two extra header rows (question text, ImportId): drop them.
    rows = [r for r in rows if not (r.get("fair_1") or "").strip() or r["fair_1"].strip().isdigit()]
    out = [{**r, **score(r, a.build, a.opp2_flipped)} for r in rows]
    if not out:
        raise SystemExit("no data rows")
    with open(a.outfile, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)

if __name__ == "__main__":
    main()
