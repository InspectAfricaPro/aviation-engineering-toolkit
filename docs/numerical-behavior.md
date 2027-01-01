# Numerical Behavior

Public numerical functions reject booleans and values that cannot be
interpreted as finite real numbers unless their documented behavior differs.

## Validation

- `require_finite_real` accepts finite real numbers and rejects booleans,
  non-real values, and non-finite values.
- `require_non_negative` additionally rejects negative values.
- `require_positive` requires a value greater than zero.
- Integer-count parameters require actual integers rather than booleans or
  floating-point values.

## Overflow and edge behavior

Some functions explicitly handle overflow:

- Weibull reliability and CDF return limiting values for extreme powers.
- Weibull PDF and hazard may return infinity for limiting cases.
- Parallel-system reliability uses `log1p` and `expm1` to preserve very small
  probabilities.

These behaviors are software-level numerical choices. They do not by
themselves establish engineering validity.
