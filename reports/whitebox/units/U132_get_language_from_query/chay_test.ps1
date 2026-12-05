# Chạy lại các test case hộp trắng của U132 (get_language_from_query) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U132.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_middleware_locale_units.py::test_get_language_from_query_exact_supported_match_sets_cookie' `
    'Unit/whitebox/test_common_middleware_locale_units.py::test_get_language_from_query_unsupported_returns_none' `
    'Unit/whitebox/test_common_middleware_locale_units.py::test_get_language_from_query_returns_none_without_param'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U132 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
