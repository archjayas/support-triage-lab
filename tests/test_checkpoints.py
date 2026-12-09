"""Keep every reference checkpoint green and starter hints actionable."""

from scripts.checkpoint import check_checkpoint


def test_all_reference_checkpoints_pass():
    """The completed app should satisfy all five module checkpoints."""
    for module in range(1, 6):
        passed, message = check_checkpoint(module, "app")
        assert passed, message


def test_each_unfinished_starter_checkpoint_returns_a_helpful_hint():
    """Unfinished learner files should fail with the corresponding TODO hint."""
    for module in range(1, 6):
        passed, message = check_checkpoint(module, "starter")
        assert not passed
        assert f"TODO {module:02d}" in message or "Complete" in message or "Implement" in message or "Finish" in message
