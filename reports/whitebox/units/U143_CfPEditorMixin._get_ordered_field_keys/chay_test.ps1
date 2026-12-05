# Chạy lại các test case hộp trắng của U143 (CfPEditorMixin._get_ordered_field_keys) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U143.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U143_CfPEditorMixin__get_ordered_field_keys.py::test_cfp_editor_mixin_get_ordered_field_keys'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U143 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
