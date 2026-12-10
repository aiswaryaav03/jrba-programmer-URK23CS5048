# Billing Bugs and Fixes

## Bug 1: Incorrect Weight Rounding

- **Problem:** The `round_up_kg()` function used `int()` which removed the decimal part instead of rounding the weight up.
- **Example:** 2.3 kg was converted to 2 kg instead of 3 kg.
- **Fix:** Used `math.ceil()` and maintained a minimum chargeable weight of 1 kg.
- **How I found it:** Wrote tests for decimal weights and minimum weight. The test failed because the function returned 2 instead of 3.

## Bug 2: Incorrect Chargeable Weight

- **Problem:** The `chargeable_weight()` function used `min()` instead of `max()`.
- **Example:** It selected the lower value between actual and volumetric weight.
- **Fix:** Changed `min()` to `max()` to select the higher weight before rounding.
- **How I found it:** Tested a parcel with 2 kg actual weight and 5 kg volumetric weight. The function incorrectly returned 2 kg.

## Bug 3: Commas in Billing Amounts

- **Problem:** The `parse_amount()` function could not convert amounts containing commas.
- **Example:** `Rs 1,250` caused a ValueError.
- **Fix:** Removed commas and currency text before converting the amount into an integer.
- **How I found it:** Tested amounts such as `Rs 1,250` and observed a ValueError.

## Bug 4: Incorrect Discount Thresholds

- **Problem:** The `discount_percent()` function used `>` instead of `>=`.
- **Example:** An amount of Rs 5,000 received 0% discount instead of 5%.
- **Fix:** Changed the comparison to `>=` so the threshold amounts are included.
- **How I found it:** Tested values at Rs 4,999, Rs 5,000, Rs 19,999 and Rs 20,000.

## Bug 5: Mutable Default Argument

- **Problem:** The `add_line()` function used an empty list as a default argument. This caused different invoices to share the same list.
- **Fix:** Changed the default argument to `None` and created a new list when no list was provided.
- **How I found it:** Called the function twice without passing a list. The second invoice incorrectly contained the first invoice's item.

## Bug 6: First Invoice Line Skipped

- **Problem:** The `invoice_total()` function started its loop at index 1, skipping the first invoice item.
- **Fix:** Changed the loop to start at index 0.
- **How I found it:** Tested invoices with one and two items. The subtotal did not include the first item's amount.

## Testing Summary

- Total automated tests: 15
- Test framework: pytest
- All 15 tests passed.
- Used `pytest.raises` to test expected exceptions.
- Used `capsys` to test CLI output.

## Git Commit History

Each billing bug was tested and fixed in a separate Git commit. The original buggy billing file was committed before making any changes.
