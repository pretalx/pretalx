# Chạy lại các test case hộp trắng của U010 (change_row) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U010.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U010_change_row.py::test_change_row_localized_dict_diffs' `
    'Unit/bo_test_c2/test_U010_change_row.py::test_change_row_default_and_file_field_diffs' `
    'Unit/bo_test_c2/test_U010_change_row.py::test_change_row_label_resolution_and_explicit_display' `
    'Unit/bo_test_c2/test_U010_change_row.py::test_change_row_boolean_fields[change0]' `
    'Unit/bo_test_c2/test_U010_change_row.py::test_change_row_choices_from_change_and_form_field' `
    'Unit/bo_test_c2/test_U010_change_row.py::test_change_row_list_and_tuple_values' `
    'Unit/bo_test_c2/test_U010_change_row.py::test_change_row_model_get_display'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U010 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
