# Chạy lại các test case hộp trắng của U094 (shortlink_view) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U094.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_views_shortlink_units.py::test_shortlink_view_raises_404_when_nothing_matches' `
    'Unit/whitebox/test_common_views_shortlink_units.py::test_shortlink_view_speaker_admin_redirect' `
    'Unit/whitebox/test_common_views_shortlink_units.py::test_shortlink_view_speaker_orga_redirect' `
    'Unit/whitebox/test_common_views_shortlink_units.py::test_shortlink_view_speaker_public_redirect' `
    'Unit/whitebox/test_common_views_shortlink_units.py::test_shortlink_view_speaker_self_redirect' `
    'Unit/whitebox/test_common_views_shortlink_units.py::test_shortlink_view_submission_redirects[allowed_perms0-/orga/sub/]' `
    'Unit/whitebox/test_common_views_shortlink_units.py::test_shortlink_view_submission_redirects[allowed_perms1-/public/sub/]' `
    'Unit/whitebox/test_common_views_shortlink_units.py::test_shortlink_view_user_admin_redirect'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U094 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
