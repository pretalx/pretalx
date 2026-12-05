# Chạy lại các test case hộp trắng của U190 (HtmlExportDownloadView.get) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U190.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U190_HtmlExportDownloadView_get.py::test_html_export_download_view_get_deletes_stale_cache_and_falls_back[None]' `
    'Unit/bo_test_c2/test_U190_HtmlExportDownloadView_get.py::test_html_export_download_view_get_serves_existing_cached_file' `
    'Unit/bo_test_c2/test_U190_HtmlExportDownloadView_get.py::test_html_export_download_view_get_skips_cache_for_async_or_cached_params[query_params0]' `
    'Unit/bo_test_c2/test_U190_HtmlExportDownloadView_get.py::test_html_export_download_view_get_without_cached_id_calls_async_download'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U190 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
