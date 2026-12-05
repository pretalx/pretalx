# U220 · `search_submissions`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/domain/queries/submission.py`](../../../../src/pretalx/submission/domain/queries/submission.py) dòng 91–116 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 12 nút, E = 15 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 15 − 12 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 3 |
| File test | [`test_submission_domain_queries_submission_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_domain_queries_submission_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 91  def search_submissions(qs, query, *, can_view_speakers, fulltext=False):
 92      """Free-text search over submissions.
 93  
 94      With ``can_view_speakers=False`` the search honours anonymisation: redacted
 95      fields are matched against the anonymised value instead of the original.
 96      With ``fulltext=True`` the search expands to abstract/description/notes/
 97      internal_notes in addition to the per-permission default fields.
 98      """
 99      if not query:
100          return qs
101      fields = ["code__icontains", "title__icontains"]
102      if fulltext:
103          fields += [
104              "description__icontains",
105              "abstract__icontains",
106              "notes__icontains",
107              "internal_notes__icontains",
108          ]
109      if not can_view_speakers:
110          return _anonymised_search(qs, query, fields)
111      filters = Q()
112      for field in fields:
113          filters |= Q(**{field: query})
114      return search_speakers(
115          qs, query, prefix="speakers__", include_email=False, or_q=filters
116      )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L99: if not query"}
  B2["L100: return qs"]
  B3{"L101–102: if fulltext"}
  B4["L103: fields += ["]
  B5{"L109: if not can_view_speakers"}
  B6["L110: return _anonymised_search(qs, query, fields)"]
  B7["L111: filters = Q()"]
  B8{"L112: for field in fields"}
  B9["L113: filters |= Q(**{field: query})"]
  B10["L114: return search_speakers("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 --> B8
  B8 -- lặp --> B9
  B8 -- thoát vòng lặp --> B10
  B9 --> B8
  B10 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L99→L100 (Đúng) | U220-WB-03 |
| 2 | L99→L101 (Sai) | U220-WB-01, U220-WB-02 |
| 3 | L102→L103 (Đúng) | U220-WB-02 |
| 4 | L102→L109 (Sai) | U220-WB-01 |
| 5 | L109→L110 (Đúng) | U220-WB-02 |
| 6 | L109→L111 (Sai) | U220-WB-01 |
| 7 | L112→L113 (lặp) | U220-WB-01 |
| 8 | L112→L114 (thoát vòng lặp) | U220-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U220-WB-01 | Kịch bản dựng trong test: delegates to search speakers when allowed | assert result == "speaker-result"; assert got_qs is qs; assert got_query == "bob"; … (+3 assert) | L99→L101 (Sai); L102→L109 (Sai); L109→L111 (Sai); L112→L113 (lặp); L112→L114 (thoát vòng lặp) | Pass |
| U220-WB-02 | Kịch bản dựng trong test: uses anonymised search when cannot view speakers | assert result == "anon-result"; assert captured["args"] == ( qs, "alice", [ "code__icontains", "title__icontains", "description__icontains", "abstract__icontains", "notes__icontains", "internal_notes__icontains", ], ) | L99→L101 (Sai); L102→L103 (Đúng); L109→L110 (Đúng) | Pass |
| U220-WB-03 | Kịch bản dựng trong test: returns qs when query empty | assert submission_queries.search_submissions(qs, "", can_view_speakers=True) is qs | L99→L100 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U220-WB-01: `Unit/whitebox/test_submission_domain_queries_submission_units.py::test_search_submissions_delegates_to_search_speakers_when_allowed`
- U220-WB-02: `Unit/whitebox/test_submission_domain_queries_submission_units.py::test_search_submissions_uses_anonymised_search_when_cannot_view_speakers`
- U220-WB-03: `Unit/whitebox/test_submission_domain_queries_submission_units.py::test_search_submissions_returns_qs_when_query_empty`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
