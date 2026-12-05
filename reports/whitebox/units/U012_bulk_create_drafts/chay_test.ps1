# Chạy lại các test case hộp trắng của U012 (bulk_create_drafts) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U012.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U012_bulk_create_drafts.py::test_bulk_create_drafts_deduplicates_tracks_failures_and_progress' `
    'Unit/bo_test_c2/test_U012_bulk_create_drafts.py::test_bulk_create_drafts_without_progress_and_save_draft_returning_none'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U012 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
