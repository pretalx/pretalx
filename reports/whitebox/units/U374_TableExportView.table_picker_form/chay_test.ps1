# Chạy lại các test case hộp trắng của U374 (TableExportView.table_picker_form) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U374.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U374_TableExportView_table_picker_form.py::test_table_export_view_table_picker_form_returns_form_when_no_table' `
    'Unit/bo_test_c2/test_U374_TableExportView_table_picker_form.py::test_table_export_view_table_picker_form_returns_none_when_table_selected'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U374 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
