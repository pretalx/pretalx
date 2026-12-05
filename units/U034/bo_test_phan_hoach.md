# U034 · `etag_cache_page` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/cache.py` (dòng 87–137)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U034_etag_cache_page.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| server_timeout | P1: None/0 -> dùng timeout; P2: số dương khác timeout | - | 0, 1, 3600 (timeout=60) |
| If-None-Match (requested_etag) | P1: vắng; P2: có, có/không dấu ngoặc kép | - | không có biên số – chỉ phân hoạch |
| key_prefix | P1: None/chuỗi; P2: callable(request,*args,**kwargs) | - | không có biên số – chỉ phân hoạch |
| cache_alias | P1: None -> 'default'; P2: tên cache khác | - | không có biên số – chỉ phân hoạch |
| trạng thái cache (cache_key, etag, response cache) | P1: cache lạnh; P2: etag khớp request; P3: etag lệch request; P4: có response cache | - | không có biên số – chỉ phân hoạch |
| should_cache(response) | P1: 200/304, không streaming, không 'private' | P2: status khác 200/304; P3: streaming; P4: Cache-Control private | không có biên số – chỉ phân hoạch |
| headers | P1: None; P2: dict header bổ sung | - | không có biên số – chỉ phân hoạch |
| timeout (client) | P1: số >= 0 | - | 0, 1, 60 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U034-BB-01 | server_timeout: P1; If-None-Match (requested_etag): P1; key_prefix: P1; cache_alias: P1; trạng thái cache (cache_key, etag, response cache): P1; should_cache(response): P1; headers: P1; timeout (client): P1 | LocMemCache rỗng; handler trả HttpResponse(b'hello', 200) | timeout=60, server_timeout=None, key_prefix=None, cache_alias=None, headers=None; GET /democon/schedule/ không If-None-Match | Handler gọi 1 lần; response 200 có ETag='"5d41402abc4b2a76b9719d911017c592"' (md5 'hello'); Cache-Control: max-age=60; caches['default'] chứa '<cache_key>_etag' với timeout=60 | Đúng như kết quả mong đợi | Pass |
| U034-BB-02 | If-None-Match (requested_etag): P2; trạng thái cache (cache_key, etag, response cache): P2; headers: P2; timeout (client): P1 | Đã gọi 1 lần (cache có etag 5d41402abc4b2a76b9719d911017c592) | timeout=60, headers={'X-Test':'1'}; GET lại với If-None-Match: '"5d41402abc4b2a76b9719d911017c592"' (có ngoặc kép) | Trả HttpResponseNotModified (304) có header X-Test='1' và Cache-Control max-age=60; handler không được gọi | Đúng như kết quả mong đợi | Pass |
| U034-BB-03 | server_timeout: P2; If-None-Match (requested_etag): P2; key_prefix: P2; trạng thái cache (cache_key, etag, response cache): P3; should_cache(response): P1; timeout (client): P1 | cache có etag 'abc' cho khoá với prefix 'p1', không có entry response; key_prefix=Mock(return_value='p1'); handler trả b'hello' | timeout=60, server_timeout=3600; GET với args=('x',), kwargs={'event':'democon'}, If-None-Match: xyz | key_prefix được gọi (request,'x',event='democon'); handler được gọi; ETag mới = md5('hello') ghi đè vào cache với timeout=3600; trả 200 với ETag mới, Cache-Control: max-age=60 | Đúng như kết quả mong đợi | Pass |
| U034-BB-04 | If-None-Match (requested_etag): P1; cache_alias: P2; trạng thái cache (cache_key, etag, response cache): P4; timeout (client): P1 | CACHES có alias 'other'; response đã được cache trong caches['other'] từ lần gọi trước với cache_alias='other' | timeout=60, cache_alias='other'; GET không If-None-Match | Trả response từ caches['other'] (200) với Cache-Control max-age=60; handler không được gọi; caches['default'] không đổi [NGHI LỖI: etag_cache_page truyền chuỗi alias vào get_cache_key(cache=...) vốn cần đối tượng cache, gây AttributeError khi cache_alias khác None] | XFAIL (NGHI LỖI: etag_cache_page truyền chuỗi alias vào get_cache_key(cache=...) vốn cần đối tượng cache -> AttributeError khi cache_alias khác None) | XFAIL |
| U034-BB-05 | If-None-Match (requested_etag): P1; trạng thái cache (cache_key, etag, response cache): P1; should_cache(response): P2 | cache rỗng; handler trả status 500 | timeout=60; GET | Trả 500 không có header ETag; không ghi etag vào cache; vẫn có Cache-Control max-age=60 | Đúng như kết quả mong đợi | Pass |
| U034-BB-06 | If-None-Match (requested_etag): P1; trạng thái cache (cache_key, etag, response cache): P1; should_cache(response): P3 | cache rỗng; handler trả StreamingHttpResponse | timeout=60; GET | Không có ETag; không ghi etag vào cache | Đúng như kết quả mong đợi | Pass |
| U034-BB-07 | If-None-Match (requested_etag): P1; trạng thái cache (cache_key, etag, response cache): P1; should_cache(response): P4 | cache rỗng; handler đặt Cache-Control: private | timeout=60; GET | Không có ETag; không ghi etag vào cache | Đúng như kết quả mong đợi | Pass |
