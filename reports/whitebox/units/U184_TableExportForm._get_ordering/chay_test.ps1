# Chạy lại các test case hộp trắng của U184 (TableExportForm._get_ordering) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U184.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U184_TableExportForm__get_ordering.py::test_table_export_form_get_ordering_sources[initial-expected3]' `
    'Unit/bo_test_c2/test_U184_TableExportForm__get_ordering.py::test_table_export_form_get_ordering_sources[bound-expected0]' `
    'Unit/bo_test_c2/test_U184_TableExportForm__get_ordering.py::test_table_export_form_get_ordering_sources[instance-expected1]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U184 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
