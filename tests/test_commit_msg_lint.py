import pytest

from commit_msg_lint import lint


@pytest.mark.parametrize(
    "message",
    [
        "fix: let fire reach the grid border",
        "test(model): cover state transitions",
        "feat!: change the wind convention",
        "docs: explain the tests\n\nAdds a table to the README.",
        "Merge pull request #3 from IgorBLQ/test/infraestrutura",
        'Revert "fix: let fire reach the grid border"',
        "fix: short title\n\n# Please enter the commit message for your changes.",
    ],
)
def test_valid_messages(message):
    assert lint(message) == []


@pytest.mark.parametrize(
    "message, expected_error",
    [
        ("", "empty"),
        ("Corrige o fogo na borda", "must look like"),
        ("fixed: something", 'type "fixed"'),
        ("fix: Let fire reach the border", "lowercase"),
        ("fix: let fire reach the border.", "period"),
        ("fix: corrige a propagação", "ASCII"),
        ("fix: " + "a" * 80, "maximum is 72"),
        ("fix: title\nbody without blank line", "blank line"),
        ("fix: title\n\n" + "b" * 101, "line 3"),
    ],
)
def test_invalid_messages(message, expected_error):
    errors = lint(message)

    assert any(expected_error in error for error in errors), errors
