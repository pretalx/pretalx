# Chạy lại các test case hộp trắng của U006 (ReviewTable.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U006.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_orga_tables_submission_units.py::test_review_table_init_explicit_flags_and_tags_exclude_branches' `
    'Unit/whitebox/test_orga_tables_submission_units.py::test_review_table_init_resolves_from_event_and_user'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U006 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
