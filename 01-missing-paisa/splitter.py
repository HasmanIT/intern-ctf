"""Split a restaurant bill evenly between friends.

The app shows each person what they owe. Last week a group of three split a
Rs 100.00 bill, everyone paid what the app said, and the restaurant was one
paisa short. Fix split_bill so the shares always add up exactly.
"""


def split_bill(total: str, people: int) -> list[str]:
    """Split `total` rupees (a string such as "100.00") between `people` people.

    Returns one share per person as a string with exactly two decimals.
    The shares must:
      * add up exactly to `total`,
      * differ from each other by at most one paisa (0.01),
      * be listed largest first.
    """
    if people < 1:
        raise ValueError("people must be at least 1")

    amount = float(total)
    share = round(amount / people, 2)
    return [f"{share:.2f}"] * people
