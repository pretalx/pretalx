from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.interfaces.forms.submission import SubmissionInfoForm


def test_V2_385_C2_L194_true_existing_instance_merges_private_tags():
    """Phủ nhánh L194->L195 (Đúng): self.instance._state.adding là False."""
    filter_mock = MagicMock(return_value=["priv"])
    form = SimpleNamespace(
        cleaned_data={"tags": ["pub"]},
        instance=SimpleNamespace(
            _state=SimpleNamespace(adding=False),
            tags=SimpleNamespace(filter=filter_mock),
        ),
    )

    assert SubmissionInfoForm.clean_tags(form) == {"pub", "priv"}
    filter_mock.assert_called_once_with(is_public=False)


def test_V2_385_C2_L194_false_new_instance_skips_private_tags():
    """Phủ nhánh L194->L196 (Sai): self.instance._state.adding là True."""
    filter_mock = MagicMock()
    form = SimpleNamespace(
        cleaned_data={},
        instance=SimpleNamespace(
            _state=SimpleNamespace(adding=True),
            tags=SimpleNamespace(filter=filter_mock),
        ),
    )

    assert SubmissionInfoForm.clean_tags(form) == set()
    filter_mock.assert_not_called()
