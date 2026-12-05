# Chạy lại các test case hộp trắng của U016 (TablePreferencesForm.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U016.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U016_TablePreferencesForm___init.py::test_table_preferences_form_init_with_selected_ordering_and_meta_defaults' `
    'Unit/bo_test_c2/test_U016_TablePreferencesForm___init.py::test_table_preferences_form_init_without_selected_or_ordering_falls_back' `
    'Unit/bo_test_c2/test_U016_TablePreferencesForm___init.py::test_table_preferences_form_requires_table'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U016 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
