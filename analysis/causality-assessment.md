# Causality Assessment — Patient Case 01

## Step 1: Review Patient Symptoms & History

- **Patient:** Female, 45 years
- **Symptoms:** Rash, itching, nausea, dizziness

Rash and itching together are the hallmark presentation of a **hypersensitivity
(allergic) reaction**. This symptom pattern is classically associated with
antibiotics — particularly beta-lactams such as amoxicillin — rather than
analgesics like paracetamol, which is only rarely linked to skin reactions.

## Step 2: Analyze Medication History & Timeline

| Day    | Event                     |
|--------|---------------------------|
| Day -5 | Amoxicillin started       |
| Day -2 | Symptoms began            |
| Day 0  | Symptoms persist          |

- Symptoms began **3 days after** starting amoxicillin — a plausible window for
  a drug-induced hypersensitivity reaction (typically 3–14 days after first
  exposure, or sooner if previously sensitized).
- Paracetamol was taken **as needed (PRN)**, so there is no clear, consistent
  temporal link between dosing and symptom onset.

## Step 3: Naranjo Algorithm Scoring

The [Naranjo Adverse Drug Reaction Probability Scale](../docs/methodology.md)
was applied to both medications. Where the case data doesn't say enough to
answer a question, it is scored as **Unknown (0)** rather than assumed — a
real assessment would follow up with the patient/prescriber to close these
gaps.

### Suspect drug: Amoxicillin

| # | Question | Answer | Score |
|---|----------|--------|-------|
| 1 | Previous conclusive reports of this reaction? | Yes — penicillin-class hypersensitivity rash is well documented | +1 |
| 2 | Did the AE appear after the drug was given? | Yes — 3 days after starting | +2 |
| 3 | Did the reaction improve on discontinuation/antidote? | Unknown — not reported | 0 |
| 4 | Did the reaction reappear on re-administration? | Unknown — not reported | 0 |
| 5 | Alternative causes that could explain the reaction on their own? | No — no other more plausible cause identified | +2 |
| 6 | Did it reappear with placebo? | Unknown | 0 |
| 7 | Drug detected in blood at toxic concentration? | Unknown | 0 |
| 8 | Dose-dependent severity? | Unknown | 0 |
| 9 | Similar reaction to same/similar drug before? | Unknown | 0 |
| 10 | Confirmed by objective evidence? | Unknown | 0 |
| **Total** | | | **+5 → Probable** |

### Alternative candidate: Paracetamol

| # | Question | Answer | Score |
|---|----------|--------|-------|
| 1 | Previous conclusive reports of this reaction? | Uncommon for paracetamol | 0 |
| 2 | Did the AE appear after the drug was given? | Unclear — PRN dosing, no consistent link | 0 |
| 5 | Alternative causes that could explain the reaction? | Yes — amoxicillin is a more plausible cause | −1 |
| 3,4,6–10 | | Unknown | 0 |
| **Total** | | | **−1 → Doubtful** |

## Conclusion

The reaction **is drug-related**, and **amoxicillin is the probable suspect
drug** (Naranjo score +5), based on:
- Classic hypersensitivity symptom pattern (rash + itching)
- Clinically plausible onset window (3 days into treatment)
- No stronger alternative explanation identified
- Paracetamol scoring far lower (−1, Doubtful) due to weak temporal
  correlation and low prior association with this symptom pattern

## Recommended Next Steps

1. Discontinue amoxicillin and reassess symptoms
2. Provide symptomatic treatment (e.g., antihistamines) and monitor for
   escalation (angioedema, breathing difficulty, anaphylaxis warrant emergency care)
3. Document the reaction as a suspected ADR in the patient's medical record
   (drug allergy/intolerance flag for amoxicillin/penicillins)
4. Report the ADR through the appropriate pharmacovigilance channel
5. If antibiotic treatment is still needed, consider a non-beta-lactam alternative

## Limitations

Several Naranjo questions were scored as Unknown because the case scenario
doesn't include dechallenge/rechallenge results, prior exposure history, or
lab confirmation. In a real pharmacovigilance workflow, these gaps would be
followed up on to refine the score.
