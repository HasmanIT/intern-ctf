from decimal import Decimal

import pytest

from splitter import split_bill


def total_of(shares):
    return sum(Decimal(s) for s in shares)


def test_even_split_still_works():
    assert split_bill("90.00", 3) == ["30.00", "30.00", "30.00"]


def test_shares_add_up_to_the_bill():
    shares = split_bill("100.00", 3)
    assert total_of(shares) == Decimal("100.00")


def test_leftover_paise_go_to_the_first_people():
    assert split_bill("0.10", 3) == ["0.04", "0.03", "0.03"]


def test_large_bills_do_not_drift():
    shares = split_bill("1000000.07", 7)
    assert total_of(shares) == Decimal("1000000.07")
    assert max(Decimal(s) for s in shares) - min(Decimal(s) for s in shares) <= Decimal("0.01")


def test_rejects_nobody():
    with pytest.raises(ValueError):
        split_bill("10.00", 0)
