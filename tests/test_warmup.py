import pytest

from warmup import longest_streak

EXAMPLES = [
    (([True, True, False, True, True, True, False],), 3),
    (([],), 0),
]


@pytest.mark.parametrize("args, expected", EXAMPLES)
def test_warmup_examples(args, expected):
    """Fails until the warm-up is solved. That's expected before the interview."""
    assert longest_streak(*args) == expected
