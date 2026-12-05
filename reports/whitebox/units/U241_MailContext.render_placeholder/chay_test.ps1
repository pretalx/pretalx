# Chạy lại các test case hộp trắng của U241 (MailContext.render_placeholder) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U241.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U241_MailContext_render_placeholder.py::test_mail_context_render_placeholder_caches_value'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U241 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
