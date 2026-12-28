"""Clean the order history and add what the app knows when a customer orders."""
import json
from pathlib import Path

import pandas as pd

RAW = Path('data/raw')
OUT = Path('data/processed')
REPORT = Path('reports/data_quality.json')
MAX_KM = 30
PEAK_HOURS = {12, 13, 14, 19, 20, 21}


def reasons(orders):
    """One reason per order. The first problem in this order counts: restaurant, distance, delivery time."""
    reason = pd.Series('', index=orders.index)
    reason[orders['minutes'].isna()] = 'no_delivery_time'
    reason[~((orders['distance_km'] > 0) & (orders['distance_km'] <= MAX_KM))] = 'bad_distance'
    reason[orders['usual_prep_min'].isna()] = 'unknown_restaurant'
    return reason


def build(orders, restaurants):
    once = orders.drop_duplicates('order_id')
    # A left join keeps orders of unknown restaurants, so that they can be rejected with a reason.
    joined = once.merge(restaurants[['restaurant_code', 'usual_prep_min']], on='restaurant_code', how='left',
                        validate='many_to_one')
    reason = reasons(joined)
    rejected = joined.loc[reason != '', list(orders.columns)].assign(reason=reason[reason != ''])
    clean = joined[reason == ''].copy()
    placed = pd.to_datetime(clean['placed_at'], format='%Y-%m-%d %H:%M')
    clean['app_promise_min'] = (25 + 4 * clean['distance_km']).round(1)
    clean['peak'] = placed.dt.hour.isin(PEAK_HOURS).map({True: 'Yes', False: 'No'})
    clean['weekday'] = placed.dt.day_name()
    counts = {'orders_read': len(orders), 'repeats_removed': len(orders) - len(once), 'rejected': len(rejected),
              'kept': len(clean)}
    return clean, rejected, counts


def main():
    clean, rejected, counts = build(pd.read_csv(RAW / 'orders.csv'), pd.read_csv(RAW / 'restaurants.csv'))
    OUT.mkdir(parents=True, exist_ok=True)
    clean.to_csv(OUT / 'orders.csv', index=False)
    rejected.to_csv(OUT / 'rejected_orders.csv', index=False)
    REPORT.write_text(json.dumps(counts, indent=2) + '\n', encoding='utf-8')
    print(counts, rejected['reason'].value_counts().to_dict())


if __name__ == '__main__':
    main()
