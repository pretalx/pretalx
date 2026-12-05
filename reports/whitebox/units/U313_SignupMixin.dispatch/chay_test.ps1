# Chạy lại các test case hộp trắng của U313 (SignupMixin.dispatch) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U313.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U139_CRUDView_get_url_pattern.py::test_signup_mixin_dispatch_redirects_anonymous_user' `
    'Unit/bo_test_c2/test_U313_SignupMixin_dispatch.py::test_signup_mixin_dispatch_delegates_for_authenticated_user'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U313 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
