PY ?= python3

.PHONY: test selftest regen mutants

test:
	$(PY) -m pytest -q -p no:cacheprovider

selftest:
	$(PY) lab/selftest.py

regen:
	$(PY) lab/regen.py

mutants:
	$(PY) mutants.py
