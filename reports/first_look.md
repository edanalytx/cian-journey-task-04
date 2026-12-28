# A first look at 8,819 clean orders

**When are orders slow?** At lunch (12:00 to 14:59) and dinner (19:00 to 21:59). A peak order takes 50.0 minutes on average, other orders 36.0. The slowest hours are 14:00 with 50.6 minutes, 20:00 with 50.5 and 12:00 with 50.2. The fastest is 22:00 with 35.0.

**How good is the promise of today?** In peak hours 85% of the orders come later than the app promised, in the other hours 33%. Rain adds about 6.6 minutes on average.

**Known when the customer orders:** `placed_at` (so also `peak` and `weekday`), `restaurant_code`, `usual_prep_min`, `distance_km`, `items`, `riders_free`, `open_orders`, `rain` and `app_promise_min`.

**Not known:** `minutes`. It is known only after the delivery, so a model may learn from it but never use it as a fact.
