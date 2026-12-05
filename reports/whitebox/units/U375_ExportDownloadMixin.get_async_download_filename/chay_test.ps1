# Chạy lại các test case hộp trắng của U375 (ExportDownloadMixin.get_async_download_filename) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U375.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U375_ExportDownloadMixin_get_async_download_filename.py::test_export_download_mixin_get_async_download_filename[!!!-export]' `
    'Unit/bo_test_c2/test_U375_ExportDownloadMixin_get_async_download_filename.py::test_export_download_mixin_get_async_download_filename[Talks Export-talks-export]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U375 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
