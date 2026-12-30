# ShelfSignal · Which size would you restock?

Download [ShelfSignal.html](ShelfSignal.html), open it offline and make a choice based on sales. Switch to sales per fully stocked day. Does your decision change?

![Size rankings by volume and rate](chart.png)

## Finding
Across 28 synthetic days, M sold 112 units and L sold 84. M was available all 28 days. L had stock on just 14. On days with positive closing stock, L sold 6 units per day versus 4 for M. S sold 63 units over 21 available days.

A buyer could test equal availability on matched weekdays before increasing the order for L. The rate does not measure lost sales. Stock availability may correlate with demand.

## Method
One row per day and size. Each day starts with zero or 12 units, with no intraday replenishment. The generator uses a repeating weekly pattern and different base rates by size. It intentionally illustrates unequal exposure. Daily inventory resets, so this is not a stock-flow ledger.

SQLite counts all sales, including sellouts, in total volume. For the rate it averages sales only when opening inventory exceeds units sold. Zero opening stock and potentially censored sellout days are excluded. A size with no qualifying day returns NULL.

## Reproduce
Run `python analysis.py` (Python 3.10+) to generate 84 shelf.csv rows, execute audit.sql, write results.csv and check the totals and edge cases. Run `node test.cjs` (Node 18+) to verify the offline snapshot and ranking controls. Rebuild the visual with `python chart.py` using matplotlib and Pillow.

Adnan Alam · AI-assisted synthetic retail analysis · No employer data
