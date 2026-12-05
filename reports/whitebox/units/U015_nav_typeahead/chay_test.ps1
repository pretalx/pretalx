# Chạy lại các test case hộp trắng của U015 (nav_typeahead) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U015.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U015_nav_typeahead.py::test_nav_typeahead_long_query_admin_with_matching_user_and_organiser_in_results' `
    'Unit/bo_test_c2/test_U015_nav_typeahead.py::test_nav_typeahead_short_query_non_admin_invalid_page' `
    'Unit/bo_test_c2/test_U015_nav_typeahead.py::test_nav_typeahead_empty_query_with_more_than_five_events' `
    'Unit/bo_test_c2/test_U015_nav_typeahead.py::test_nav_typeahead_long_query_no_submission_events_and_organiser_not_in_results'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U015 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
