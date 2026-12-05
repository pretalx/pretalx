# Chạy lại các test case hộp trắng của U163 (AsyncFileDownloadMixin.handle_async_download) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U163.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U163_AsyncFileDownloadMixin_handle_async_download.py::test_handle_async_download_dispatches_to_check_status_and_start' `
    'Unit/bo_test_c2/test_U163_AsyncFileDownloadMixin_handle_async_download.py::test_handle_async_download_invalid_or_disallowed_cached_file_redirects[None-None]' `
    'Unit/bo_test_c2/test_U163_AsyncFileDownloadMixin_handle_async_download.py::test_handle_async_download_serves_valid_cached_file'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U163 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
