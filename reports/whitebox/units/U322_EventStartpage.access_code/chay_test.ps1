# Chạy lại các test case hộp trắng của U322 (EventStartpage.access_code) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U322.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U322_EventStartpage_access_code.py::test_event_startpage_access_code_returns_matching_code' `
    'Unit/bo_test_c2/test_U322_EventStartpage_access_code.py::test_event_startpage_access_code_returns_none_when_missing_or_empty[/?access_code=]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U322 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
