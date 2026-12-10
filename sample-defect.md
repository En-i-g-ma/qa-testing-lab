# Illustrative defect report (hypothetical)

**ID:** DEMO-001  
**Title:** Adding the same item replaces the existing quantity rather than increasing it  
**Environment:** Fictional basket prototype; version unspecified  
**Severity:** Major — calculated subtotal may be incorrect  
**Priority:** High  
**Status:** Example only; not a verified defect in the supplied implementation

## Steps
1. Start with an empty basket.
2. Add item A priced at 125 minor units, quantity 1.
3. Add the same SKU with quantity 3.
4. Check basket quantity and total.

**Expected:** Quantity 4, total 500.  
**Hypothetical actual:** Quantity 3, total 375.

## Regression
The included automated test checks that quantity increments to 4. Retest the original scenario after a fix. Record actual evidence and build version for a real issue rather than assuming reproducibility.
