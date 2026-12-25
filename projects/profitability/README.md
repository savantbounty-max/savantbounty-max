# Business Profitability Simulator

[Next release · itemized cost requirements](requirements.md) · [Technical feasibility and reproducible comparison](feasibility.md). The commands below run the current flat-cost calculator.

**How much volume could a café lose after raising its price and still earn the same monthly profit?**

A café sells 1,200 meals at ₹250 each. Each costs ₹150 to prepare, and monthly fixed costs are ₹100,000. At ₹260, it needs to sell **1,091 meals** to preserve its ₹20,000 monthly profit. That leaves room for 109 fewer sales. All figures are illustrative.

## Run the comparison

From the repository root with Python 3.10+ and the standard library, run

```bash
cd projects/profitability
python3 simulator.py
python3 simulator.py --target-profit 20000
python3 simulator.py --prices 260 --variable 150 --fixed 100000 --units 1091
python3 -m unittest -v
```

| Price | Contribution per meal | Meals to break even | Profit at 1,200 meals |
| ---: | ---: | ---: | ---: |
| ₹240 | ₹90 | 1,112 | ₹8,000 |
| ₹250 | ₹100 | 1,000 | ₹20,000 |
| ₹260 | ₹110 | 910 | ₹32,000 |

The optional `--target-profit` column shows the minimum whole meals needed for a nonnegative monthly profit goal at each price. Without it, the original output stays the same.

Break-even covers fixed costs. Preserving the original profit requires covering another ₹20,000. Divide ₹120,000 by ₹110 and round up. At 1,090 meals the café earns ₹19,900. At 1,091 it earns ₹20,010.

## How the model works

```text
Validate inputs → Convert money to minor units → Compare each price
                                                  ├─ Contribution per unit
                                                  ├─ Whole units to break even
                                                  └─ Profit at stated volume
```

The [model](simulator.py) uses integers for money so fractional amounts stay exact. It rounds volume upward because the café sells whole meals. Positive fixed costs cannot be covered when each sale contributes zero or less. The [tests](test_simulator.py) cover these boundaries, invalid inputs and the baseline. They also verify that one fewer sale would miss the target.

Use one currency with up to two decimal places. The model assumes a single product and constant unit costs. It holds demand fixed for each comparison. Actual demand at the new price is unknown. A useful next step is to estimate how often demand might fall below 1,091 meals.

[All projects](../README.md)
