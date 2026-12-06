"""V2-043 (SpeakerOrgaSerializer.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.event, field có trong self.fields, cfp.request_<field> / cfp.require_<field>
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.api.serializers.speaker import SpeakerOrgaSerializer


def _make_request(*, request_avatar=False, require_avatar=False, request_availabilities=False, require_availabilities=False):
    cfp = SimpleNamespace(
        request_avatar=request_avatar,
        require_avatar=require_avatar,
        request_availabilities=request_availabilities,
        require_availabilities=require_availabilities,
    )
    event = SimpleNamespace(cfp=cfp)
    return SimpleNamespace(
        event=event,
        query_params=SimpleNamespace(getlist=lambda *args: []),
    )


def test_V2_043_BB_01():
    req = _make_request(request_avatar=False, request_availabilities=False)
    ser = SpeakerOrgaSerializer(context={"request": req})
    assert "avatar" not in ser.fields
    assert "availabilities" not in ser.fields


def test_V2_043_BB_02():
    req = _make_request(request_avatar=True, require_avatar=False)
    ser = SpeakerOrgaSerializer(context={"request": req})
    assert "avatar_url" in ser.fields
    assert ser.fields["avatar_url"].required is False


def test_V2_043_BB_03():
    req = _make_request(
        request_avatar=False,
        request_availabilities=True,
        require_availabilities=True,
    )
    ser = SpeakerOrgaSerializer(context={"request": req}, omit=["avatar"])
    assert "availabilities" in ser.fields
    assert ser.fields["availabilities"].required is True


def test_V2_043_BB_04():
    ser = SpeakerOrgaSerializer()
    assert "availabilities" in ser.fields
    assert ser.fields["availabilities"].required is False
