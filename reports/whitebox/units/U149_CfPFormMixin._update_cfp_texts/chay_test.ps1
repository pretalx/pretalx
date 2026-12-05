# Chạy lại các test case hộp trắng của U149 (CfPFormMixin._update_cfp_texts) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U149.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U149_CfPFormMixin__update_cfp_texts.py::test_cfp_form_mixin_update_cfp_texts_early_returns_and_updates'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U149 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
