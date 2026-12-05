# Chạy lại các test case hộp trắng của U137 (PretalxTable.has_event_permission) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U137.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U137_PretalxTable_has_event_permission.py::test_pretalx_table_has_event_permission_branches'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U137 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
