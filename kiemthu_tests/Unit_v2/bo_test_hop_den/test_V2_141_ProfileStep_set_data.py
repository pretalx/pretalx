"""V2-141 (ProfileStep.set_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self có request, request.method, POST avatar_action
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from pretalx.cfp.flow.steps import ProfileStep


class _Session(dict):
    modified = False


_rf = RequestFactory()


def _make_request(event, *, method="get", post_data=None):
    if method == "post":
        request = _rf.post(f"/{event.slug}/submit/tmp1/profile/", data=post_data or {})
    else:
        request = _rf.get(f"/{event.slug}/submit/tmp1/profile/")
    request.event = event
    request.session = _Session(
        {"cfp": {"tmp1": {"data": {"profile": {}}, "initial": {}, "files": {}}}}
    )
    request.resolver_match = SimpleNamespace(kwargs={"event": event.slug, "tmpid": "tmp1"})
    return request


@pytest.mark.parametrize(
    "method, post_data, expected_action",
    [
        ("post", {"avatar_action": "remove"}, "remove"),
        ("post", {"avatar_action": "keep"}, None),
        ("post", {}, None),
        ("get", None, None),
    ],
    ids=["V2-141-BB-01", "V2-141-BB-02", "V2-141-BB-03", "V2-141-BB-04"],
)
def test_profile_step_set_data(method, post_data, expected_action):
    event = SimpleNamespace(slug="conf")
    request = _make_request(event, method=method, post_data=post_data)
    step = ProfileStep(event)
    step.request = request
    step.set_data({"name": "A"})
    stored = request.session["cfp"]["tmp1"]["data"]["profile"]
    assert stored["name"] == "A"
    if expected_action:
        assert stored["avatar_action"] == expected_action
    else:
        assert "avatar_action" not in stored


# NGHI LỖI: BaseCfPStep.__init__ gán request=None nên hasattr(self, 'request') luôn True; self.request.method ném AttributeError khi step chưa gán request
def test_V2_141_BB_05():
    event = SimpleNamespace(slug="conf")
    step = ProfileStep(event)  # chưa gán request (request=None)
    step.cfp_session = {"data": {"profile": {}}, "initial": {}, "files": {}}
    step.set_data({"name": "A"})
    assert step.cfp_session["data"]["profile"] == {"name": "A"}
