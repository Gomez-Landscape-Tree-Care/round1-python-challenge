from challenge import EVENTS, current_location


def test_environment_ready():
    """Passes as soon as your setup works."""
    assert len(EVENTS) == 5


def test_sample_output():
    """Fails until the challenge is solved. That's expected before the interview."""
    assert current_location(EVENTS) == {'CREW-1': '88 Maple Dr', 'CREW-2': '40 Elm Ave'}
