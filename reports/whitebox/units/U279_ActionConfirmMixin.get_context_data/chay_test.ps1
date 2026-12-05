# Chạy lại các test case hộp trắng của U279 (ActionConfirmMixin.get_context_data) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U279.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U279_ActionConfirmMixin_get_context_data.py::test_action_confirm_mixin_get_context_data_handles_callable_and_static_values'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U279 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
