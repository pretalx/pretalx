# Chạy lại các test case hộp trắng của U051 (get_font_css) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U051.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U051_get_font_css.py::test_get_font_css_text_and_both_fonts_with_font_face' `
    'Unit/bo_test_c2/test_U051_get_font_css.py::test_get_font_css_heading_only_without_font_face' `
    'Unit/bo_test_c2/test_U051_get_font_css.py::test_get_font_css_returns_empty_when_no_registered_or_matching_fonts' `
    'Unit/bo_test_c2/test_U051_get_font_css.py::test_get_font_css_returns_empty_when_no_fonts_configured'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U051 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
