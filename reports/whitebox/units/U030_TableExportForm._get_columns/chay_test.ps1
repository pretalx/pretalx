# Chạy lại các test case hộp trắng của U030 (TableExportForm._get_columns) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U030.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U030_TableExportForm__get_columns.py::test_table_export_form_get_columns_sources_and_filtering[fallback-expected4]' `
    'Unit/bo_test_c2/test_U030_TableExportForm__get_columns.py::test_table_export_form_get_columns_sources_and_filtering[bound-expected0]' `
    'Unit/bo_test_c2/test_U030_TableExportForm__get_columns.py::test_table_export_form_get_columns_sources_and_filtering[instance-expected1]' `
    'Unit/bo_test_c2/test_U030_TableExportForm__get_columns.py::test_table_export_form_get_columns_sources_and_filtering[live_table-expected2]' `
    'Unit/bo_test_c2/test_U030_TableExportForm__get_columns.py::test_table_export_form_get_columns_sources_and_filtering[preferences-expected3]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U030 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
