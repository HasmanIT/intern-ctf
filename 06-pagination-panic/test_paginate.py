import pytest

from paginate import paginate

ITEMS = [f"item-{n}" for n in range(1, 24)]  # 23 items


def test_rejects_bad_arguments():
    with pytest.raises(ValueError):
        paginate(ITEMS, 0, 10)
    with pytest.raises(ValueError):
        paginate(ITEMS, 1, 0)


def test_first_page_starts_at_the_first_item():
    result = paginate(ITEMS, 1, 10)
    assert result["items"] == ITEMS[:10]
    assert result["has_next"] is True


def test_last_partial_page_is_counted_and_returned():
    result = paginate(ITEMS, 3, 10)
    assert result["total_pages"] == 3
    assert result["items"] == ITEMS[20:]
    assert result["has_next"] is False


def test_exact_fit_has_no_extra_page():
    result = paginate(ITEMS[:20], 2, 10)
    assert result["total_pages"] == 2
    assert result["items"] == ITEMS[10:20]
    assert result["has_next"] is False


def test_page_past_the_end_is_empty():
    result = paginate(ITEMS, 9, 10)
    assert result["items"] == []
    assert result["has_next"] is False
