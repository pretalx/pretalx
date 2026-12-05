# Chạy lại các test case hộp trắng của U092 (PretalxTable._merge_ordering) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U092.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U092_PretalxTable__merge_ordering.py::test_pretalx_table_merge_ordering_branches'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U092 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
