# HLTH-20463: Pure Lean 4 Formal Resolution of HLTH-20463: Nutrition-Sensitive Value Chains, Post-Harvest Loss Preservation, Affordability, and Biofortification Supermodularity

[![Verify Lean 4](https://github.com/sntntHb/hlth-20463-nutrition-sensitive-value-chains-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20463-nutrition-sensitive-value-chains-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25486749.svg)](https://doi.org/10.5281/zenodo.25486749)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20463** (Summer L. Allen and Alan de Brauw, *"Nutrition sensitive value chains: Theory, progress, and open questions"*, *Global Food Security*, Vol. 16, pp. 22–28, 2018, `doi:10.1016/j.gfs.2017.07.002`).

## Verification
```bash
lean -o NutritionSensitiveValueChainsResolution.olean NutritionSensitiveValueChainsResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25486749`](https://doi.org/10.5281/zenodo.25486749)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25486748`](https://doi.org/10.5281/zenodo.25486748)
