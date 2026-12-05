# Chạy lại các test case hộp trắng của U151 (JsonSubfieldMixin.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U151.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U151_JsonSubfieldMixin___init.py::test_json_subfield_mixin_init_with_existing_instance_and_no_obj' `
    'Unit/bo_test_c2/test_U151_JsonSubfieldMixin___init.py::test_json_subfield_mixin_init_with_obj_kwarg_and_mixed_initial' `
    'Unit/bo_test_c2/test_U151_JsonSubfieldMixin___init.py::test_json_subfield_mixin_init_with_self_obj_and_none_payload'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U151 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
