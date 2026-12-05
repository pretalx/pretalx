# Chạy lại các test case hộp trắng của U090 (PretalxTable.order_by) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U090.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U090_PretalxTable_order_by.py::test_pretalx_table_order_by_setter_branches'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U090 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
