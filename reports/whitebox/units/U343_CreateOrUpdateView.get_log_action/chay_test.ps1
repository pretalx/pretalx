# Chạy lại các test case hộp trắng của U343 (CreateOrUpdateView.get_log_action) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U343.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U343_CreateOrUpdateView_get_log_action.py::test_create_or_update_view_get_log_action[create-.create]' `
    'Unit/bo_test_c2/test_U343_CreateOrUpdateView_get_log_action.py::test_create_or_update_view_get_log_action[update-.update]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U343 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
