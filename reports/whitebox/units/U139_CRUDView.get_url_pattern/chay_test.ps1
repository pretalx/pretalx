# Chạy lại các test case hộp trắng của U139 (CRUDView.get_url_pattern) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U139.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_agenda_talk_units.py::test_signup_mixin_dispatch_redirects_anonymous_user' `
    'Unit/whitebox/test_common_views_generic_units.py::test_crud_view_get_url_pattern[False-unknown-None]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U139 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
