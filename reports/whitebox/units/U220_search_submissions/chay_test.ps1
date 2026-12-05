# Chạy lại các test case hộp trắng của U220 (search_submissions) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U220.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_submission_domain_queries_submission_units.py::test_search_submissions_delegates_to_search_speakers_when_allowed' `
    'Unit/whitebox/test_submission_domain_queries_submission_units.py::test_search_submissions_uses_anonymised_search_when_cannot_view_speakers' `
    'Unit/whitebox/test_submission_domain_queries_submission_units.py::test_search_submissions_returns_qs_when_query_empty'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U220 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
