"""V2-131 (V1SubmitterAccessCodeSerializer.to_representation) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): instance.tracks (phần tử đầu tiên track), instance.submission_types (phần tử đầu tiên submission_type), self.context.get('request') & tham số expand
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.api.serializers.access_code import V1SubmitterAccessCodeSerializer

from pretalx.api.serializers.mixins import PretalxSerializer

def _make_rel(first_obj):
    qs = SimpleNamespace(first=lambda: first_obj)
    return SimpleNamespace(order_by=lambda *args: qs)

def _make_serializer(monkeypatch, request=None):
    monkeypatch.setattr(PretalxSerializer, "to_representation", lambda self, inst: {"code": "ABC"})
    s = V1SubmitterAccessCodeSerializer.__new__(V1SubmitterAccessCodeSerializer)
    s.parent = None
    s._context = {"request": request} if request is not None else {}
    s._track_serializer = SimpleNamespace(
        to_representation=MagicMock(side_effect=lambda obj: {"id": obj.pk, "type": "track"})
    )
    s._submission_type_serializer = SimpleNamespace(
        to_representation=MagicMock(side_effect=lambda obj: {"id": obj.pk, "type": "st"})
    )
    return s

def _make_request(expand=None):
    params = {"expand": expand} if expand else {}
    return SimpleNamespace(query_params=params, GET=params)

def test_V2_131_BB_01_empty_relations_no_request(monkeypatch):
    s = _make_serializer(monkeypatch, request=None)
    inst = SimpleNamespace(tracks=_make_rel(None), submission_types=_make_rel(None))
    data = s.to_representation(inst)
    assert data == {"code": "ABC", "track": None, "submission_type": None}

def test_V2_131_BB_02_relations_present_no_expand(monkeypatch):
    s = _make_serializer(monkeypatch, request=_make_request())
    inst = SimpleNamespace(
        tracks=_make_rel(SimpleNamespace(pk=10)),
        submission_types=_make_rel(SimpleNamespace(pk=20)),
    )
    data = s.to_representation(inst)
    assert data == {"code": "ABC", "track": 10, "submission_type": 20}

def test_V2_131_BB_03_expand_track_only(monkeypatch):
    s = _make_serializer(monkeypatch, request=_make_request("track"))
    inst = SimpleNamespace(
        tracks=_make_rel(SimpleNamespace(pk=10)),
        submission_types=_make_rel(SimpleNamespace(pk=20)),
    )
    data = s.to_representation(inst)
    assert data["track"] == {"id": 10, "type": "track"}
    assert data["submission_type"] == 20

def test_V2_131_BB_04_expand_submission_type_only(monkeypatch):
    s = _make_serializer(monkeypatch, request=_make_request("submission_type"))
    inst = SimpleNamespace(
        tracks=_make_rel(SimpleNamespace(pk=10)),
        submission_types=_make_rel(SimpleNamespace(pk=20)),
    )
    data = s.to_representation(inst)
    assert data["track"] == 10
    assert data["submission_type"] == {"id": 20, "type": "st"}

def test_V2_131_BB_05_expand_both(monkeypatch):
    s = _make_serializer(monkeypatch, request=_make_request("track,submission_type"))
    inst = SimpleNamespace(
        tracks=_make_rel(SimpleNamespace(pk=10)),
        submission_types=_make_rel(SimpleNamespace(pk=20)),
    )
    data = s.to_representation(inst)
    assert data["track"] == {"id": 10, "type": "track"}
    assert data["submission_type"] == {"id": 20, "type": "st"}

def test_V2_131_BB_06_expand_both_but_relations_empty(monkeypatch):
    s = _make_serializer(monkeypatch, request=_make_request("track,submission_type"))
    inst = SimpleNamespace(tracks=_make_rel(None), submission_types=_make_rel(None))
    data = s.to_representation(inst)
    assert data["track"] is None
    assert data["submission_type"] is None
    s._track_serializer.to_representation.assert_not_called()
    s._submission_type_serializer.to_representation.assert_not_called()
