# Chạy lại các test case hộp trắng của U130 (LocaleSet.get) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U130.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_cfp_views_locale_units.py::test_locale_set_get_updates_authenticated_user_without_event' `
    'Unit/whitebox/test_cfp_views_locale_units.py::test_locale_set_get_ignores_invalid_locale' `
    'Unit/whitebox/test_cfp_views_locale_units.py::test_locale_set_get_sets_cookie_for_anonymous_user' `
    'Unit/whitebox/test_cfp_views_locale_units.py::test_locale_set_get_updates_speaker_profile_and_uses_fallback_utc'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U130 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
