# Business Rules – Milk Collection Reconciliation

## 1. Reporting Period
- Reporting period: November 2026.
- Include centre collection dates from 1 November to 30 November 2026.
- Exclude receipts belonging to October collections.

## 2. Centre Data
- Identify records using centre code, collection date and shift.
- When duplicate records exist, retain the latest upload based on `uploaded_at`.
- Convert AMCU litres into kilograms using a factor of 1.030.
- C04 manual spring-balance entries are already in kilograms and must not be converted again.

## 3. Plant Receipt Data
- Morning shift: 06:00–13:59.
- Evening shift: 18:00–02:59.
- Evening receipts arriving between midnight and 02:59 belong to the previous collection date.
- Sum multiple plant receipts belonging to the same shift.

## 4. Special Operational Cases
- C13 evening collection on 22 November was diverted to a local khoa maker and excluded from normal reconciliation.
- Rejected milk remains included in plant dock weight and is reported separately.
- Plant receipts arriving after midnight on 1 December can belong to the 30 November evening collection.

## 5. Reconciliation Calculations

Weight variance percentage:

(Plant Weight − Centre Weight) / Centre Weight × 100

Fat kilograms:

Weight × Fat Percentage / 100

SNF kilograms:

Weight × SNF Percentage / 100

Fat and SNF quantities are summed in kilograms rather than averaging percentages.

## 6. Weight Variance Status

- OK: −0.5% to +0.2%.
- CHECK: −1.0% to below −0.5%, or above +0.2% to +0.5%.
- INVESTIGATE: Outside the above ranges.

Fat and SNF variance:
- OK: Within ±1%.
- CHECK: Beyond ±1% up to ±2%.
- INVESTIGATE: Beyond ±2%.

The overall centre status follows the worst status among weight, fat and SNF.

## 7. Measurement Adjustment
- S2 receipts before 20 November 2026, 14:00, received an estimated correction factor of 1.00792598.
- The adjustment is an estimate because the actual calibration correction was not documented.

## 8. Normal Handling-Loss Threshold
The normal handling-loss threshold is 0.5%.

The adjusted overall variance was approximately −0.3323%, within this threshold.
