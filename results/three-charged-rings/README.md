# A twist transition for three charged rings on a sphere

**Status:** Public research draft. Novelty not established; not peer reviewed.

[Read the paper](paper.md) · [Download the PDF](paper.pdf) · [Review record](REVIEW.md)

Three equally populated regular polygons of unit charges lie at heights −h, 0, and h on a unit sphere. The rings can rotate about their common axis, but the vertices on each ring remain equally spaced.

The paper gives a unique threshold at which the outer phases switch from split to aligned. It gives exact thresholds for one and two charges per ring, bounds the large-ring limiting constant, and shows that near the equator the rigid optimum can be beaten when individual charges may slide along their own latitudes, even though it remains a strict local minimum modulo common rotation.

This is a constrained Coulomb problem. It does not resolve the unrestricted Thomson problem.

## Reproduce the interval checks

From this directory:

```sh
python3 checks/limit_bracket_integer.py
python3 checks/limit_bracket_mpmath.py
python3 checks/fixed_latitude_mpmath.py
```

The integer bracket check uses only the Python standard library. The other two use `mpmath` (replayed with version 1.3.0). These scripts check the numerical enclosures in Appendix A, not the full proof.
