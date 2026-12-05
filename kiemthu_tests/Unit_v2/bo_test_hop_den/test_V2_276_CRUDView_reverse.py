"""V2-276 (CRUDView.reverse) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.namespace, action, instance
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.common.views import generic as generic_module

from pretalx.common.views.generic import CRUDView

@pytest.mark.parametrize(
    ("namespace", "url_name", "action", "instance", "rev_kwargs", "expected_url_name"),
    [
        ("orga", "rooms", "update", SimpleNamespace(pk=5), {"pk": 5}, "orga:rooms.update"),
        (None, "rooms", "list", None, {}, "rooms.list"),
        ("", "tracks", "create", None, {}, "tracks.create"),
    ],
    ids=["V2-276-BB-01", "V2-276-BB-02", "V2-276-BB-03"],
)
def test_crud_view_reverse_partitions(
    monkeypatch, namespace, url_name, action, instance, rev_kwargs, expected_url_name
):
    captured = {}

    def stub_reverse(name, kwargs=None):
        captured["name"] = name
        captured["kwargs"] = kwargs
        return f"/fake/{name}"

    monkeypatch.setattr(generic_module, "reverse", stub_reverse)
    view = SimpleNamespace(
        url_name=url_name,
        namespace=namespace,
        get_reverse_kwargs=MagicMock(return_value=rev_kwargs),
    )

    result = CRUDView.reverse(view, action, instance=instance)
    assert result == f"/fake/{expected_url_name}"
    assert captured == {"name": expected_url_name, "kwargs": rev_kwargs}
    view.get_reverse_kwargs.assert_called_once_with(action, instance)
