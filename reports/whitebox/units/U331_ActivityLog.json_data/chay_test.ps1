# Chạy lại các test case hộp trắng của U331 (ActivityLog.json_data) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U331.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U331_ActivityLog_json_data.py::test_activity_log_json_data_returns_data_when_truthy' `
    'Unit/bo_test_c2/test_U331_ActivityLog_json_data.py::test_activity_log_json_data_returns_empty_dict_when_falsy[None]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U331 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
