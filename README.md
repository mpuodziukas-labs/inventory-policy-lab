# Inventory Policy Lab

Shows: on one public retail dataset, a method for deriving reorder point, safety stock and order quantity from weekly demand. Formulas are tested against hand-worked textbook cases, and a seeded simulation tests the result. The simulation shows the method lands near its target, not on it. Mean achieved cycle service level is 94.0% against a 95% target. 9 of 40 SKUs miss by more than the 3-point tolerance (results below). Run it in under a minute: `make test`.

<!-- if-then:begin sha=417ec443 -->
Rejects an inventory change unless tests turn red on each planted formula fault.

| if | then | expect |
|---|---|---|
| you want to see eight planted one-line source faults each killed by the test suite | run `python3 mutants.py` | exit 0, last lines below |

```text
killed   m5 lab/forecast.py: moving average over the oldest window
killed   m6 lab/forecast.py: exponential smoothing starts at zero
killed   m7 lab/rootcause.py: demand variance not scaled by lead time
killed   m8 lab/pipeline.py: review period dropped from the protection interval
mutants killed 8/8
```

| caught | limit |
|---|---|
| control green; mutants killed 8/8; EOQ without the factor 2 killed; safety stock variance scaled by L squared killed; reorder trigger off by one killed | One year of public retail demand, resampled per SKU. Trend, seasonality and week-to-week correlation are not represented. |

Exit 0 means these checks passed on this repo's own cases. It does not grade any other result.
<!-- if-then:end -->

A buyer for 40 fast-moving retail SKUs has to decide how much to order, when to reorder and how much safety stock to hold. The buyer should not carry more cash in stock than the service target requires. This lab takes 52 weeks of real demand and forecasts it. It derives the economic order quantity, reorder point and safety stock for a 95 percent cycle service target. It then replays each policy against thousands of simulated weeks with variable lead time. The replay shows whether the target is actually met, and which SKUs miss it and why.

## Run it in 60 seconds

Python 3.10 or newer (CI runs 3.11). Only pytest is needed, installed from a hash-locked file:

```
python3 -m pip install --require-hashes -r requirements-dev.txt
make test
```

All targets:

```
make test       # unit tests, hand-worked formula cases, drift test (stdlib + pytest)
make selftest   # plants a wrong formula, exits 0 only if the simulation check catches it
make regen      # rebuilds report/index.html, docs/recommendation.md, results/*.csv and the block below
make mutants    # applies 8 one-line source edits to a temp copy; exits 0 only if the tests fail on every one (it first needs a green suite)
```

Open `report/index.html` for the static report and read `docs/recommendation.md` for the findings. The data is vendored in `data/`; to rebuild it from the source download see `data/SOURCE.md`.

## Quickstart

```sh
make test
```

## Results

<!-- RESULTS:START -->
Forecast backtest: one-step-ahead rolling origin, 26 weeks minimum training, 26 test weeks per SKU.

| Method | WAPE, all 40 SKUs |
|---|---|
| Naive (last week) | 63.4% |
| Moving average (4 weeks) | 51.7% |
| Simple exponential smoothing (alpha 0.3) | 49.7% |

Simple exponential smoothing beats the naive forecast on WAPE for 40 of 40 SKUs.

Policy check by simulation (5200 weeks per SKU, seed 20261117), target cycle service level 95%, tolerance 3 points:

| Measure | Value |
|---|---|
| Target cycle service level | 95.0% |
| Mean achieved cycle service level | 94.0% |
| Mean achieved fill rate | 99.2% |
| SKUs meeting target | 31 of 40 |

Service level sensitivity (all 40 SKUs, assumptions in `config.json`):

| Target service level | z | Safety stock (units) | Safety stock holding cost per year (GBP) | Total holding cost per year (GBP) |
|---|---|---|---|---|
| 90.0% | 1.282 | 25,504 | 9,267 | 24,688 |
| 95.0% | 1.645 | 32,734 | 11,894 | 27,316 |
| 97.5% | 1.960 | 39,005 | 14,173 | 29,594 |
| 99.0% | 2.326 | 46,296 | 16,822 | 32,244 |
<!-- RESULTS:END -->

## Honesty Statement

- Demand is real: the UCI Online Retail dataset (Chen, D. (2015), https://doi.org/10.24432/C5BW33, CC BY 4.0), aggregated to ISO weeks for the 40 SKUs with the most weeks of sales.
- The source has no lead times, ordering costs or holding costs. `config.json` states the assumptions. Lead time is 1, 2 or 3 weeks, with mean 2 and standard deviation 0.5. Ordering cost is 50 per order. The annual holding rate is 25 percent of median selling price. Change them and `make regen` recomputes everything. The policy numbers show how the method behaves under those assumptions, not what this retailer actually pays.
- The formulas follow published sources listed in `SPEC.md` with the line relied on. Where this lab substitutes something (WAPE for MAPE because weekly demand has zeros) `SPEC.md` says so.
- Every number in the block above is produced by `make regen` and checked by a test.

## Limitations

- Simulated demand is an independent resampling of each SKU's own 52 weeks, so trend, seasonality and week-to-week correlation are not represented.
- The safety stock formula assumes normal demand and independence of demand and lead time. SKUs with strongly skewed demand fall short of target, which the recommendation lists.
- One year of data is short for seasonal lines; the backtest has 26 test weeks per SKU.
- There is no supplier data, so supplier performance, procurement terms and logistics cost are not analysed. Only holding and ordering cost assumptions are modelled; there is no wider financial model.
- Price stands in for unit cost, and lost sales are assumed on a shortage (no backorders).
- The analysis is a worked example on one public dataset, not a connection to any ERP or planning system.
