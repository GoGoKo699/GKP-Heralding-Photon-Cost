# Reproduce the finite checks

Use Python 3.11 or later from the repository root. Install numpy in the active Python environment.

~~~sh
python3 verification/check.py
~~~

The [executable checks](check.py) test finite cases. The [proof](../science/proof.md) supplies the general argument. See the [overview](../README.md) for the physical scope.

## Photon added grid

[Proof](../science/photon-added-grid.md) · [Script](check_photon_added_grid.py)

Integrates the limiting density on a displaced small disk by polar midpoint quadrature. It compares three photon numbers to their analytic peak coefficients and does not optimize finite circuits.

Run with Python 3.11 or later with NumPy at the repository root, keeping assertions enabled.

```bash
python3 verification/check_photon_added_grid.py
```

Expected output follows.

```text
1 0.735024 0.735759
2 0.5408 0.541341
4 0.390343 0.390734
```
