"""One test for each point that code can check, on 9 orders worked out by hand."""
from pathlib import Path

import pandas as pd

from src.clean_orders import build

F = Path(__file__).parent / 'fixtures'
CLEAN, REJECTED, COUNTS = build(pd.read_csv(F / 'orders.csv'), pd.read_csv(F / 'restaurants.csv'))
ROWS = CLEAN.set_index('order_id')


def test_ac1_a_repeat_is_kept_once_and_counted():
    assert (CLEAN['order_id'] == 'F1').sum() == 1 and COUNTS['repeats_removed'] == 1


def test_ac2_bad_orders_are_set_aside_with_a_reason():
    assert REJECTED.set_index('order_id')['reason'].to_dict() == {
        'F3': 'unknown_restaurant', 'F4': 'bad_distance', 'F5': 'bad_distance', 'F6': 'no_delivery_time',
        'F8': 'unknown_restaurant'}       # three problems: the first one counts
    assert set(CLEAN['order_id']) == {'F1', 'F2', 'F7'}


def test_ac3_new_columns():
    assert (ROWS.loc['F1', 'app_promise_min'], ROWS.loc['F1', 'peak'], ROWS.loc['F1', 'weekday']) == (35.0, 'Yes', 'Monday')
    assert ROWS.loc['F2', 'peak'] == 'No' and ROWS.loc['F7', 'peak'] == 'Yes' and ROWS.loc['F1', 'usual_prep_min'] == 9


def test_ac4_the_counts_add_up():
    assert COUNTS['orders_read'] == COUNTS['repeats_removed'] + COUNTS['rejected'] + COUNTS['kept'] == 9
