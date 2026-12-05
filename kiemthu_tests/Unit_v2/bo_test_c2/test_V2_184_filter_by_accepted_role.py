from unittest.mock import MagicMock

from pretalx.person.domain.queries.profile import filter_by_accepted_role


def test_V2_184_C2_01_speaker_true_branch():
    """Phủ nhánh L160→L161 (True)."""
    qs = MagicMock()
    filtered = object()
    qs.filter.return_value = filtered

    result = filter_by_accepted_role(qs, "speaker")

    assert result is filtered
    qs.filter.assert_called_once_with(accepted_submission_count__gt=0)


def test_V2_184_C2_02_submitter_true_branch():
    """Phủ nhánh L160→L162 (False), L162→L163 (True)."""
    qs = MagicMock()
    filtered = object()
    qs.filter.return_value = filtered

    result = filter_by_accepted_role(qs, "submitter")

    assert result is filtered
    qs.filter.assert_called_once_with(accepted_submission_count=0)


def test_V2_184_C2_03_other_role_false_branch():
    """Phủ nhánh L160→L162 (False), L162→L164 (False)."""
    qs = MagicMock()

    result = filter_by_accepted_role(qs, "all")

    assert result is qs
    qs.filter.assert_not_called()
