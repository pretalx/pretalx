# Chạy lại các test case hộp trắng của U069 (ProfileView.post) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U069.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_cfp_views_user_units.py::test_profile_view_post_questions_form[False]' `
    'Unit/whitebox/test_cfp_views_user_units.py::test_profile_view_post_login_form[False-changed_data1]' `
    'Unit/whitebox/test_cfp_views_user_units.py::test_profile_view_post_login_form[True-changed_data0]' `
    'Unit/whitebox/test_cfp_views_user_units.py::test_profile_view_post_profile_form[False]' `
    'Unit/whitebox/test_cfp_views_user_units.py::test_profile_view_post_cancel_email_change' `
    'Unit/whitebox/test_cfp_views_user_units.py::test_profile_view_post_falls_back_to_super_get' `
    'Unit/whitebox/test_cfp_views_user_units.py::test_profile_view_post_profile_form[True]' `
    'Unit/whitebox/test_cfp_views_user_units.py::test_profile_view_post_questions_form[True]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U069 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
