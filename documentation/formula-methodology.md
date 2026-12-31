
# Formula Methodology

## 1. Duplicate Detection

**Objective:** Identify repeated centre records using centre code, collection date and shift.

Formula:

```excel
=COUNTIFS(C:C,C2,D:D,D2,E:E,E2)
```

**How it works:**
- `C:C` checks the centre code.
- `D:D` checks the collection date.
- `E:E` checks the shift.
- A result greater than 1 indicates a repeated key.

**Resolution:** Compare `uploaded_at` timestamps and retain the latest upload for each centre/date/shift combination.

## 2. Unit Standardisation

**Objective:** Convert centre collection litres into kilograms.

Formula:

```excel
=Litres*1.03
```

The conversion factor used was 1.030 kg per litre.

**Important exception:** Six C04 manual entries were already recorded in kilograms, so they were not multiplied by 1.03.

## 3. Plant Receipt Processing

**Objective:** Assign plant receipts to the correct collection shift.

- Morning shift (M): 06:00–13:59.
- Evening shift (E): 18:00–02:59.
- Evening receipts arriving after midnight belong to the previous collection date.

Multiple receipts belonging to the same shift were summed.

## 4. Centre-to-Plant Reconciliation

**Objective:** Calculate the difference between centre collection and plant receipt weights.

Formula:

```excel
=(Plant_Weight-Centre_Weight)/Centre_Weight*100
```

**Interpretation:**
- Negative result: Plant recorded less weight.
- Positive result: Plant recorded more weight.
- Zero: Both weights match.

## 5. Fat and SNF Calculations

Fat kilograms:

```excel
=Weight_kg*Fat_Percentage/100
```

SNF kilograms:

```excel
=Weight_kg*SNF_Percentage/100
```

Fat and SNF kilograms were calculated at shift level and then summed.

Percentages were not averaged across shifts.

## 6. Exception Investigation

Nine exceptions were documented, including:
- Duplicate uploads.
- Incorrect manual measurement units.
- S2 dock-scale measurement issue.
- Diverted milk.
- Overnight receipt timing differences.
- Split plant receipts.
- C11 quality discrepancies.
- Rejected milk.

## 7. Sensitivity Analysis

The final reconciliation was tested using:
- Conversion factor 1.030.
- Lower conversion factor 1.028.
- Higher conversion factor 1.032.
- Exclusion of C04 and C07.

The adjusted variance ranged from approximately -0.1393% to -0.5247%.

## 8. Final Result

- Centre collection: 2,036,312.376 kg.
- Adjusted plant receipt: 2,029,544.871 kg.
- Adjusted variance: -0.3323%.
- Normal handling-loss threshold: 0.5%.

**Limitation:** The S2 dock-scale correction was estimated from observed reconciliation patterns because the actual calibration amount was not documented.
