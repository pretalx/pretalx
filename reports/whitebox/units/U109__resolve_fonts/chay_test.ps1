# Chạy lại các test case hộp trắng của U109 (_resolve_fonts) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U109.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_submission_cards_units.py::test_resolve_fonts_uses_registered_variants[variants_by_font0-expected0]' `
    'Unit/whitebox/test_submission_cards_units.py::test_resolve_fonts_uses_registered_variants[variants_by_font1-expected1]' `
    'Unit/whitebox/test_submission_cards_units.py::test_resolve_fonts_when_plugin_fonts_lack_regular_variant' `
    'Unit/whitebox/test_submission_cards_units.py::test_resolve_fonts_without_matching_settings_returns_defaults' `
    'Unit/whitebox/test_submission_cards_units.py::test_resolve_fonts_without_event_returns_defaults'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U109 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
