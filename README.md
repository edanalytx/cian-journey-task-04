# Delivery times of a food app

Cleans 12 weeks of orders, 3 March to 25 May 2025.

## Run it

```bash
make setup
make data
make test
```

`make data` writes the clean orders to `data/processed/orders.csv`, the bad ones with a reason to `data/processed/rejected_orders.csv` and the counts to `reports/data_quality.json`. A first look is in `reports/first_look.md`.
