# Changelog

- docs: quickstart and selftest entry point
- fix: CI tests expect the hash-locked install
- docs: scoped headline to the 94.0 percent result, added pinned install and Python version, disclosed 2 stale CI tests
- test: SPEC rows cite the test that proves them; feat: make mutants runs an in-repo mutant runner
- spec: problem, exits, trace table, pipeline, standards
- test: hand-worked formula, forecast, simulation and trace tests
- feat: vendored weekly demand extract and fetch script
- feat: formulas, forecast, simulation, root cause, selftest
- feat: report, recommendation, README results block, CI
- docs: changelog
- test: receipts for selftest and regen
- test: trace, report and README drift tests; trace table recounted
- test: edge tests for simulation, extract, report and regen; spec row statuses
- test: pin service range, negative buffer, no-cycle, min order, selftest control, description
- fix: WAPE, MAE and zero-length window raise clear errors; pipeline names the SKU
- fix: constant-demand skewness is 0 by convention; decompose rejects zero variance
- fix: reject negative windows, actuals and decompose inputs, mae length mismatch; pin skewness and error chain
- fix: pin wape check order, reject length mismatch and non-finite inputs
- test: pin length-before-finite order in wape and mae, meets_target boundary
- test: pin draw fallback, short-history average, lead-time weights, tie and marker handling; drop unused next-week forecast
- fix: regen rejects reversed or duplicated README markers before writing; pin render, extract, config, message and order-loop behaviour; tests renamed by subject
- fix: render takes the SKU count from the summary; pin fetch, extract, config, message and Makefile behaviour
- fix: reject bad simulate, moving-average, backtest and empty-workbook inputs; pin config, message, ranking and fetch-default behaviour
- fix: reject ragged series, empty forecast series and bad simulate history, warm-up, window and lead types; extract exits on under one full week and tolerates a missing description
- fix: simulate rejects an infinite reorder point, fractional warm-up and non-finite order quantity; data files and config are validated up front and regen writes nothing when a run fails; CI workflow and guard order pinned
- fix: config must list service levels 0.95 and 0.975 and keep the target and every level in [0.5, 1)
- fix: validate every config key, reject padded codes, strict number cells, BOM-safe UTF-8, pin check order
- fix: invalid UTF-8 in config or README raises a named ValueError; test: pin config order and bounds, encodings, units and price cells, simulate stockout window, ses start, selftest exits and lines
- fix: NaN and infinity rejected in the formulas, weeks must ascend and match across SKUs, duplicate or padded price rows rejected, JSON errors named, MAE error names the SKU, chart bars fit any level count, exact-level lookup; test: pin 24 surviving mutants and add hand-worked MAE, overall WAPE and extract-fixture tests
- fix: iso_week cells must be year, dash, W and a two-digit week 01 to 53, else a named ValueError; test: pin 14 more surviving mutants (finite messages, week order, case-distinct codes, chart widths, repeated levels), extra config keys, and list the ten proved equivalents
- fix: a one-week demand file raises the empty test window ValueError, not StatisticsError; test: pin 15 surviving week-format and CI mutants, every week 00 to 99 and every one-character edit of a valid week against a regex-free oracle, and list thirteen proved equivalents
- fix: non-object config, over-long csv cells, missing files and ses alpha outside (0, 1] raise a named ValueError; test: pin 12 more surviving mutants and the short-series error order, and list thirteen proved equivalents
- test: pin 8 more surviving mutants (other read errors are not renamed, a cell of 300000 characters, the csv limit restored on every path); SPEC lists two proved equivalents and the non-UTF-8 data file rule
- fix: a SKU with zero demand in every week is named in the pipeline error; test: pin surviving mutant I2924 (tiny and subnormal variance totals) and list three proved equivalents
- fix: other eoq errors keep the SKU, a non-finite order quantity or variance total raises a named ValueError; test: pin eight surviving mutants
- test: pin seven surviving mutants (zero-demand message for a SKU with some demand, variance total from the lead part, negative reorder point, shortage flag, README byte order mark) and list three proved equivalents
- docs: receipts label each red-first run and the empty regen diff
## 2026-12-16

- docs: first-screen if/then block, control map with OSCAL file, plainer README prose

## Unreleased
- docs: plain wording in README (2026-12-14)
- docs: SPEC rows name the command that checks them (2026-12-14)

## 2026-12-13

- ci: hash-locked test dependencies (--require-hashes) and SHA-pinned actions

