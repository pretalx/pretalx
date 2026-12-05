# Chạy lại các test case hộp trắng của U034 (etag_cache_page) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U034.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_views_cache_units.py::test_etag_cache_page_keeps_existing_etag_and_sets_header' `
    'Unit/whitebox/test_common_views_cache_units.py::test_etag_cache_page_recomputes_etag_and_returns_304_when_matches_request' `
    'Unit/whitebox/test_common_views_cache_units.py::test_etag_cache_page_returns_304_on_matching_cached_etag' `
    'Unit/whitebox/test_common_views_cache_units.py::test_etag_cache_page_returns_cached_response_when_no_etag_match' `
    'Unit/whitebox/test_common_views_cache_units.py::test_etag_cache_page_skips_caching_when_should_cache_false'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U034 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
