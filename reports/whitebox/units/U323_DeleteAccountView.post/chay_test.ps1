# Chạy lại các test case hộp trắng của U323 (DeleteAccountView.post) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U323.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U323_DeleteAccountView_post.py::test_delete_account_view_post_confirmed' `
    'Unit/bo_test_c2/test_U323_DeleteAccountView_post.py::test_delete_account_view_post_unconfirmed'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U323 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
