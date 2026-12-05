# Chạy lại các test case hộp trắng của U042 (CfPEditorMixin._build_field_data) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U042.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U042_CfPEditorMixin__build_field_data.py::test_cfp_editor_mixin_build_field_data_auto_hidden_and_plain_form' `
    'Unit/bo_test_c2/test_U042_CfPEditorMixin__build_field_data.py::test_cfp_editor_mixin_build_field_data_auto_required_and_dict_labels' `
    'Unit/bo_test_c2/test_U042_CfPEditorMixin__build_field_data.py::test_cfp_editor_mixin_build_field_data_hidden_returns_none'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U042 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
