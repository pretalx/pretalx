# Chạy lại các test case hộp trắng của U138 (PretalxTable.as_values) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U138.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U138_PretalxTable_as_values.py::test_pretalx_table_export_columns_and_as_values'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U138 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
