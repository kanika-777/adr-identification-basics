# ADR Identification Basics — Task 1

Virtual internship project: analyzing a patient case scenario to determine whether
a reported reaction is a genuine **Adverse Drug Reaction (ADR)**, and if so, which
medication is the likely cause.

## Objective

Given a patient's symptoms, medication history, and timeline:
1. Review the patient's symptoms and history
2. Analyze the medication history and timeline
3. Identify whether the reaction is drug-related, and if so, the suspect drug

## Repo structure

```
adr-identification-basics/
├── README.md
├── case-study/
│   └── patient-case-01.md      # The raw patient scenario data
├── analysis/
│   └── causality-assessment.md # The full write-up: reasoning + Naranjo score + conclusion
├── docs/
│   └── methodology.md          # Background on the Naranjo Algorithm / WHO-UMC criteria
└── tools/
    └── naranjo_calculator.py   # Small script to score any case against the Naranjo Algorithm
```

## Summary of findings (Case 01)

A 45-year-old female developed rash, itching, nausea, and dizziness 3 days after
starting amoxicillin. Based on timeline plausibility and known drug reaction
profiles, **amoxicillin is assessed as the probable cause** (Naranjo score: see
`analysis/causality-assessment.md` for full scoring and reasoning).

## How to use the calculator

```bash
python3 tools/naranjo_calculator.py
```

Answers the 10 standard Naranjo Algorithm questions interactively and returns a
score + causality category (Doubtful / Possible / Probable / Definite).

## Methodology

This project uses the **Naranjo Adverse Drug Reaction Probability Scale**, a
widely used, standardized questionnaire for assessing the likelihood that a drug
caused an observed adverse reaction. See `docs/methodology.md` for details.
