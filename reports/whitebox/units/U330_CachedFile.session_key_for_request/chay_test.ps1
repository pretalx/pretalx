# Chạy lại các test case hộp trắng của U330 (CachedFile.session_key_for_request) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U330.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U330_CachedFile_session_key_for_request.py::test_session_key_for_request_returns_none_when_session_key_missing[None]' `
    'Unit/bo_test_c2/test_U330_CachedFile_session_key_for_request.py::test_session_key_for_request_returns_salted_key_when_present'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U330 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
