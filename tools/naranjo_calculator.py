#!/usr/bin/env python3
"""
Naranjo Adverse Drug Reaction Probability Scale calculator.

Run this script and answer the 10 standard questions (yes / no / unknown)
for a suspect drug. It prints the total score and causality category.

Usage:
    python3 naranjo_calculator.py
"""

QUESTIONS = [
    # (question text, {"yes": pts, "no": pts, "unknown": pts})
    ("Are there previous conclusive reports on this reaction?",
     {"yes": 1, "no": 0, "unknown": 0}),
    ("Did the adverse event appear after the suspected drug was administered?",
     {"yes": 2, "no": -1, "unknown": 0}),
    ("Did the adverse reaction improve when the drug was discontinued or a "
     "specific antagonist was administered?",
     {"yes": 1, "no": 0, "unknown": 0}),
    ("Did the adverse reaction reappear when the drug was re-administered?",
     {"yes": 2, "no": -1, "unknown": 0}),
    ("Are there alternative causes that could on their own have caused the reaction?",
     {"yes": -1, "no": 2, "unknown": 0}),
    ("Did the reaction reappear when a placebo was given?",
     {"yes": -1, "no": 1, "unknown": 0}),
    ("Was the drug detected in the blood (or other fluids) in concentrations "
     "known to be toxic?",
     {"yes": 1, "no": 0, "unknown": 0}),
    ("Was the reaction more severe when the dose was increased, or less "
     "severe when the dose was decreased?",
     {"yes": 1, "no": 0, "unknown": 0}),
    ("Did the patient have a similar reaction to the same or similar drug "
     "in any previous exposure?",
     {"yes": 1, "no": 0, "unknown": 0}),
    ("Was the adverse event confirmed by any objective evidence?",
     {"yes": 1, "no": 0, "unknown": 0}),
]


def category(score: int) -> str:
    if score >= 9:
        return "Definite"
    if score >= 5:
        return "Probable"
    if score >= 1:
        return "Possible"
    return "Doubtful"


def ask(question: str) -> str:
    while True:
        answer = input(f"{question}\n  [y]es / [n]o / [u]nknown: ").strip().lower()
        if answer in ("y", "yes"):
            return "yes"
        if answer in ("n", "no"):
            return "no"
        if answer in ("u", "unknown", ""):
            return "unknown"
        print("  Please answer y, n, or u.")


def main():
    drug = input("Suspect drug name: ").strip() or "Suspect drug"
    print(f"\nScoring Naranjo Algorithm for: {drug}\n" + "-" * 40)

    total = 0
    for question, points in QUESTIONS:
        answer = ask(question)
        total += points[answer]
        print()

    print("=" * 40)
    print(f"Drug: {drug}")
    print(f"Total Naranjo score: {total}")
    print(f"Causality category: {category(total)}")


if __name__ == "__main__":
    main()
