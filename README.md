# Vending Machine
A terminal based vending machine simulator written in Python. View the price list \ menu, choose an item, pay with cash. View previous transactions by reading the file.
## Features
- Optional price list before ordering
- Snacks, sweets, sandwiches and drinks
- Accepts UK coins from 1p to £2
- Calculates change
- Lets you cancel a payment
- Saves completed purchases to `bought.txt`
## Requirements
- Python 3.6 or later
- No external libraries
## How to run
```bash
python main.py
```
## How to use
1. Type `y` to see the prices, or `n` to skip.
2. Enter how many items you want.
3. Type the item name exactly as listed, for example `Crisps(1)`.
4. Enter coins one at a time, for example `£1` or `20p`.
5. Enter `.` when you have finished paying, or `!` to cancel.
## Price list
| Item      | Option 1 | Option 2 |
|-----------|----------|----------|
| Crisps    | £0.50    | £0.50    |
| Chocolate | £0.75    | £0.80    |
| Sweets    | £0.40    | £0.60    |
| Sandwich  | £1.20    | £1.40    |
| Drink     | £0.95    | £1.50    |
## What I learned
- Using dictionaries
- Input validation using `try`/`except`
- Writing to files
- Using escape characters `(\n)`
## Future improvements
- Stock levels for each item
- Numbered menu instead of typing item names
- A GUI
