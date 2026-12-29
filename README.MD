# Delivery Fee Calculator

Calculates delivery fees in rupees based on delivery type and parcel quantity.

## Rates

- Standard: Rs. 100 per parcel
- Priority: Rs. 150 per parcel
- Express: Rs. 200 per parcel

The `calculate_fee(kind, quantity)` function returns the total fee. It raises
`ValueError` for an unknown delivery type or a quantity below 1.

## Run the tests

```bash
python -m unittest -v test_fee.py