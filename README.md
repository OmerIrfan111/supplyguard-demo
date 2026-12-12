# supplyguard-demo

A small, **deliberately insecure** Python app used to demonstrate
[SupplyGuard](https://github.com/OmerIrfan111/supplyguard). Do not deploy it or copy its code.

It contains, on purpose:

- outdated libraries with published security advisories (`requirements.txt`);
- risky code that a code scanner should find (`app/users.py`).

Every commit to `main` is checked by SupplyGuard: it finds the problems, its rules decide what
to do, and it opens fix pull requests that a person reviews and merges.

Run the tests with `python -m pytest -q`.
