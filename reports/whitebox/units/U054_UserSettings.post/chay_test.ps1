# Chạy lại các test case hộp trắng của U054 (UserSettings.post) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U054.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U054_UserSettings_post.py::test_user_settings_post_token_revoke[False]' `
    'Unit/bo_test_c2/test_U054_UserSettings_post.py::test_user_settings_post_login_form[False]' `
    'Unit/bo_test_c2/test_U054_UserSettings_post.py::test_user_settings_post_token_upgrade[False]' `
    'Unit/bo_test_c2/test_U054_UserSettings_post.py::test_user_settings_post_cancel_email_change' `
    'Unit/bo_test_c2/test_U054_UserSettings_post.py::test_user_settings_post_invalid_falls_back_to_get' `
    'Unit/bo_test_c2/test_U054_UserSettings_post.py::test_user_settings_post_login_form[True]' `
    'Unit/bo_test_c2/test_U054_UserSettings_post.py::test_user_settings_post_profile_form' `
    'Unit/bo_test_c2/test_U054_UserSettings_post.py::test_user_settings_post_token_form' `
    'Unit/bo_test_c2/test_U054_UserSettings_post.py::test_user_settings_post_token_revoke[True]' `
    'Unit/bo_test_c2/test_U054_UserSettings_post.py::test_user_settings_post_token_upgrade[True]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U054 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
