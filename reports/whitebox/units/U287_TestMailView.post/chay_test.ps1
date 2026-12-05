# Chạy lại các test case hộp trắng của U287 (TestMailView.post) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U287.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U287_TestMailView_post.py::test_test_mail_view_post_logs_error_when_send_fails[exc0]' `
    'Unit/bo_test_c2/test_U287_TestMailView_post.py::test_test_mail_view_post_without_admins_shows_error'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U287 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
