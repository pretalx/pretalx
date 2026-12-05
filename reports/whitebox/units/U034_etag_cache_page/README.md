# U034 · `etag_cache_page`

**Đã phủ đủ C2: 14/14 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/cache.py`](../../../../src/pretalx/common/views/cache.py) dòng 87–137 |
| Độ phức tạp Radon (CC) | 17 |
| CFG | N = 17 nút, E = 23 cạnh |
| V(G) = số quyết định + 1 | 7 + 1 = 8 (= E − N + 2 = 23 − 17 + 2) |
| Nhánh C2 | 14/14 |
| Số test case | 5 |
| File test | [`test_common_views_cache_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_views_cache_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 87  def etag_cache_page(
 88      timeout,
 89      *,
 90      cache_alias=None,
 91      key_prefix=None,
 92      server_timeout=None,
 93      request=None,
 94      request_args=None,
 95      request_kwargs=None,
 96      handler=None,
 97      headers=None,
 98  ):
 99      server_timeout = server_timeout or timeout
100      requested_etag = get_requested_etag(request)
101      if callable(key_prefix):
102          key_prefix = key_prefix(request, *request_args, **request_kwargs)
103  
104      cache = caches[cache_alias or "default"]
105      cache_key = get_cache_key(request, key_prefix, "GET", cache=cache_alias)
106      etag_suffix = "_etag"
107      current_etag = cache.get(f"{cache_key}{etag_suffix}") if cache_key else None
108  
109      if current_etag and requested_etag and current_etag != requested_etag:
110          current_etag = None
111      elif requested_etag and current_etag == requested_etag:
112          return patched_response(HttpResponseNotModified(), timeout, headers=headers)
113  
114      if cache_key and (cached_response := cache.get(cache_key)):
115          return patched_response(cached_response, timeout, headers=headers)
116  
117      response = cache_page(
118          timeout=server_timeout, cache=cache_alias, key_prefix=key_prefix
119      )(handler)(request, *request_args, **request_kwargs)
120      if not should_cache(request, response):
121          return patched_response(response, timeout, headers=headers)
122  
123      cache_key = cache_key or learn_cache_key(
124          request, response, timeout, key_prefix, cache=cache_alias
125      )
126  
127      if not current_etag:
128          current_etag = get_etag(response)
129          cache.set(f"{cache_key}{etag_suffix}", current_etag, timeout=server_timeout)
130  
131      # If an ETag was requested and we forgot about it, but now our response matches the
132      # requested ETag, return 304
133      if requested_etag and current_etag == requested_etag:
134          return patched_response(HttpResponseNotModified(), timeout, headers=headers)
135  
136      response["ETag"] = f'"{current_etag}"'
137      return patched_response(response, timeout, headers=headers)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L99–101: if callable(key_prefix)"}
  B2["L102: key_prefix = key_prefix(request, *request_args, **request_k…"]
  B3{"L104–109: if current_etag and requested_etag and (current_etag != req…"}
  B4["L110: current_etag = None"]
  B5{"L111: if requested_etag and current_etag == requested_etag"}
  B6["L112: return patched_response(HttpResponseNotModified(), timeout,…"]
  B7{"L114: if cache_key and (cached_response := cache.get(cache_key))"}
  B8["L115: return patched_response(cached_response, timeout, headers=h…"]
  B9{"L117–120: if not should_cache(request, response)"}
  B10["L121: return patched_response(response, timeout, headers=headers)"]
  B11{"L123–127: if not current_etag"}
  B12["L128–129: current_etag = get_etag(respo… … cache.set(f#quot;{cache_key}{…"]
  B13{"L133: if requested_etag and current_etag == requested_etag"}
  B14["L134: return patched_response(HttpResponseNotModified(), timeout,…"]
  B15["L136–137: response[#quot;ETag#quot;] = … … return patched_response(respo…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B7
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> EXIT
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> EXIT
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> B13
  B13 -- Đúng --> B14
  B13 -- Sai --> B15
  B14 --> EXIT
  B15 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L101→L102 (Đúng) | U034-WB-03 |
| 2 | L101→L104 (Sai) | U034-WB-02, U034-WB-01, U034-WB-04, U034-WB-05 |
| 3 | L109→L110 (Đúng) | U034-WB-04 |
| 4 | L109→L111 (Sai) | U034-WB-02, U034-WB-01, U034-WB-05, U034-WB-03 |
| 5 | L111→L112 (Đúng) | U034-WB-03 |
| 6 | L111→L114 (Sai) | U034-WB-02, U034-WB-01, U034-WB-05 |
| 7 | L114→L115 (Đúng) | U034-WB-04 |
| 8 | L114→L117 (Sai) | U034-WB-02, U034-WB-01, U034-WB-05 |
| 9 | L120→L121 (Đúng) | U034-WB-05 |
| 10 | L120→L123 (Sai) | U034-WB-02, U034-WB-01 |
| 11 | L127→L128 (Đúng) | U034-WB-02 |
| 12 | L127→L133 (Sai) | U034-WB-01 |
| 13 | L133→L134 (Đúng) | U034-WB-02 |
| 14 | L133→L136 (Sai) | U034-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U034-WB-01 | Kịch bản dựng trong test: keeps existing etag and sets header | assert response.status_code == 200; assert response["ETag"] == '"existing-etag"' | L101→L104 (Sai); L109→L111 (Sai); L111→L114 (Sai); L114→L117 (Sai); L120→L123 (Sai); L127→L133 (Sai); L133→L136 (Sai) | Pass |
| U034-WB-02 | Kịch bản dựng trong test: recomputes etag and returns 304 when matches request | assert response.status_code == 304; assert dummy_cache.store["learned_etag"] == expected_etag | L101→L104 (Sai); L109→L111 (Sai); L111→L114 (Sai); L114→L117 (Sai); L120→L123 (Sai); L127→L128 (Đúng); L133→L134 (Đúng) | Pass |
| U034-WB-03 | Kịch bản dựng trong test: returns 304 on matching cached etag | assert response.status_code == 304; assert response["X-Custom"] == "1" | L101→L102 (Đúng); L109→L111 (Sai); L111→L112 (Đúng) | Pass |
| U034-WB-04 | Kịch bản dựng trong test: returns cached response when no etag match | assert response.content == b"cached-body" | L101→L104 (Sai); L109→L110 (Đúng); L114→L115 (Đúng) | Pass |
| U034-WB-05 | Kịch bản dựng trong test: skips caching when should cache false | assert response.content == b"uncached"; assert "ETag" not in response | L101→L104 (Sai); L109→L111 (Sai); L111→L114 (Sai); L114→L117 (Sai); L120→L121 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U034-WB-01: `Unit/whitebox/test_common_views_cache_units.py::test_etag_cache_page_keeps_existing_etag_and_sets_header`
- U034-WB-02: `Unit/whitebox/test_common_views_cache_units.py::test_etag_cache_page_recomputes_etag_and_returns_304_when_matches_request`
- U034-WB-03: `Unit/whitebox/test_common_views_cache_units.py::test_etag_cache_page_returns_304_on_matching_cached_etag`
- U034-WB-04: `Unit/whitebox/test_common_views_cache_units.py::test_etag_cache_page_returns_cached_response_when_no_etag_match`
- U034-WB-05: `Unit/whitebox/test_common_views_cache_units.py::test_etag_cache_page_skips_caching_when_should_cache_false`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
