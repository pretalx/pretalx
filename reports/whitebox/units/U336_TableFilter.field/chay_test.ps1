# Chạy lại các test case hộp trắng của U336 (TableFilter.field) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U336.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_tables_filters_units.py::test_table_filter_field_prefers_explicit_field_then_name[-status]' `
    'Unit/whitebox/test_common_tables_filters_units.py::test_table_filter_field_prefers_explicit_field_then_name[custom_field-custom_field]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U336 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
