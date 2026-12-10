# Test plan — fictional shopping basket

## Scope
Basket calculations, item quantity, price consistency and input validation. Checkout, authentication, network and payment processing are out of scope.

| ID | Scenario | Test input | Expected result | Priority |
|---|---|---|---|---|
| TC-01 | Empty basket | Create basket | Total = 0 | High |
| TC-02 | Add item | A, 125 units, qty 2 | Total = 250 | High |
| TC-03 | Repeated SKU | Add A qty 1 then qty 3 | Quantity = 4 | High |
| TC-04 | Multiple items | A 125, B 300 × 2 | Total = 725 | High |
| TC-05 | Remove item | Add then remove A | Total = 0 | High |
| TC-06 | Unknown item | Remove missing SKU | Clear error, no mutation | Medium |
| TC-07 | Invalid quantity | Zero, decimal, negative | Input rejected | High |
| TC-08 | Free item | Price zero | Accepted, total = 0 | Medium |
| TC-09 | Changed price | Add existing SKU at changed price | Rejected; basket unchanged | High |

## Exit criteria
All automated tests pass. Unexpected behavior is documented with environment, steps, actual and expected result, evidence, and reproducibility. Retest a fix before closing the associated defect.
