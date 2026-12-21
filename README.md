# HLTH-20463: Pure Lean 4 Formal Resolution of HLTH-20463: Nutrition-Sensitive Value Chains, Post-Harvest Loss Preservation, Affordability, and Biofortification Supermodularity

[![Verify Lean 4](https://github.com/sntntHb/hlth-20463-nutrition-sensitive-value-chains-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20463-nutrition-sensitive-value-chains-lean4/actions/workflows/verify-lean4.yml)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20463** (Summer L. Allen and Alan de Brauw, *"Nutrition sensitive value chains: Theory, progress, and open questions"*, *Global Food Security*, Vol. 16, pp. 22–28, 2018, `doi:10.1016/j.gfs.2017.07.002`).

## Verification
```bash
lean -o NutritionSensitiveValueChainsResolution.olean NutritionSensitiveValueChainsResolution.lean
python3 verify_all.py
```
