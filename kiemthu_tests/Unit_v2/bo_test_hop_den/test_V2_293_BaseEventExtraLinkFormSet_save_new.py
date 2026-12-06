"""V2-293 (BaseEventExtraLinkFormSet.save_new) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): commit, self.role
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest
from django.forms.models import BaseInlineFormSet

from pretalx.event.interfaces.forms.event import BaseEventFooterLinkFormSet


@pytest.mark.parametrize("commit", [True, False], ids=["V2-293-BB-01", "V2-293-BB-02"])
def test_extra_link_save_new(monkeypatch, commit):
    saved_instances = []

    def fake_save_new(self, form, commit=True):
        inst = SimpleNamespace(pk=None, role=None)

        def fake_save():
            inst.pk = 1
            saved_instances.append(inst)

        inst.save = fake_save
        return inst

    monkeypatch.setattr(BaseInlineFormSet, "save_new", fake_save_new)
    formset = BaseEventFooterLinkFormSet.__new__(BaseEventFooterLinkFormSet)
    form = SimpleNamespace(cleaned_data={"label": "Imprint", "url": "https://x.org"})

    instance = formset.save_new(form, commit=commit)
    assert instance.role == "footer"
    if commit:
        assert instance.pk is not None
        assert saved_instances == [instance]
    else:
        assert instance.pk is None
        assert saved_instances == []
