import pytest

import algorithms
import billing
import models
import vps
def test_round_up_kg():
    assert billing.round_up_kg(2.3) == 3
    assert billing.round_up_kg(0.2) == 1
    assert billing.round_up_kg(4) == 4