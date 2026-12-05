# V2-225 (DedraftMixin.get_form_kwargs) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.cfp.flow.base import DedraftMixin

pytestmark = pytest.mark.unit


class _BaseFormView:
    def get_form_kwargs(self):
        return {"prefix": "info"}


class _DedraftView(DedraftMixin, _BaseFormView):
    pass


def test_v2_225_c2_branch_l356_true_sets_dedraft_key():
    """Nhánh L356->L357 (Đúng): self.dedraft_submission truthy -> gán result[self.dedraft_key]."""
    draft = SimpleNamespace(pk=10)
    view = _DedraftView()
    view.dedraft_key = "instance"
    view.dedraft_submission = draft

    result = view.get_form_kwargs()

    assert result == {"prefix": "info", "instance": draft}


def test_v2_225_c2_branch_l356_false_skips_dedraft_key():
    """Nhánh L356->L358 (Sai): self.dedraft_submission falsy -> trả về result không sửa."""
    view = _DedraftView()
    view.dedraft_key = "instance"
    view.dedraft_submission = None

    result = view.get_form_kwargs()

    assert result == {"prefix": "info"}
