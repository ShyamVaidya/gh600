# gh600
Hands on labs for GH-600 exam 

## Currency converter

`src/currency_converter.py` provides `usd_to_inr` and `usd_to_eur`. Pass the
exchange rate as the second argument (INR or EUR per USD); rates are not
retrieved automatically.

```python
from src.currency_converter import usd_to_eur, usd_to_inr

rupees = usd_to_inr(10.0, 83.5)
euros = usd_to_eur(10.0, 0.92)
```

Run the unit tests with `python -m pytest`.

## GST calculator

`src/gst_calculator.py` calculates exclusive and inclusive GST amounts. GST
rates are supplied as percentages.

```python
from src.gst_calculator import calculate_gst, calculate_gst_total

gst = calculate_gst(100.0, 18.0)
total = calculate_gst_total(100.0, 18.0)
```
