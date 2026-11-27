"""Split a list of search results into pages for the product catalogue."""

import math  # noqa: F401  (you may find this useful)


def paginate(items: list, page: int, per_page: int) -> dict:
    """Return one page of `items`.

    Pages are numbered from 1. The result is a dict with:
      items        the items on this page (an empty list if the page is past the end)
      page         the page number that was asked for
      total_pages  how many pages there are in total (0 when there are no items)
      has_next     True if there is a page after this one

    Raise ValueError if page < 1 or per_page < 1.
    """
    if page < 1 or per_page < 1:
        raise ValueError("page and per_page must be at least 1")

    total_pages = len(items) // per_page
    start = page * per_page
    end = start + per_page
    return {
        "items": items[start:end],
        "page": page,
        "total_pages": total_pages,
        "has_next": end < len(items) - 1,
    }


def page_numbers(total_pages: int) -> list[int]:
    """The page links to show under the results: 1, 2, ..., total_pages."""
    return list(range(1, total_pages + 1))


def describe(result: dict) -> str:
    """A short label such as 'Page 2 of 5'."""
    return f"Page {result['page']} of {max(result['total_pages'], 1)}"

