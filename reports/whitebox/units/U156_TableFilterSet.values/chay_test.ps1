# Chạy lại các test case hộp trắng của U156 (TableFilterSet.values) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U156.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U156_TableFilterSet_values.py::test_table_filter_set_values_applies_initials_when_no_params_present' `
    'Unit/bo_test_c2/test_U156_TableFilterSet_values.py::test_table_filter_set_values_uses_empty_querydict_when_unavailable'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U156 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
