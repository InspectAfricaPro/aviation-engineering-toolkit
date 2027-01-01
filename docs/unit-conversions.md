# Unit Conversions

The aerospace namespace provides common reference conversions.

```python
from aviation_engineering_toolkit.analysis.aerospace import (
    convert_length,
    convert_pressure,
    convert_speed,
    convert_temperature,
    convert_time,
)
```

## Supported units

| Quantity | Units |
|---|---|
| Length | `m`, `km`, `ft`, `nmi` |
| Speed | `m/s`, `km/h`, `kn` |
| Pressure | `Pa`, `kPa`, `psi` |
| Time | `s`, `min`, `h`, `day` |
| Temperature | `K`, `C`, `F` |

```python
convert_length(1.0, "nmi", "m")  # 1852.0
convert_temperature(20.0, "C", "K")  # 293.15
convert_pressure(1.0, "psi", "kPa")
```

Unsupported source or target units raise `ValueError`. Non-finite values raise
`ValueError`, and non-real values raise `TypeError`.
