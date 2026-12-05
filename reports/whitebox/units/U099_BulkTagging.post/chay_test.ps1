# Chạy lại các test case hộp trắng của U099 (BulkTagging.post) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U099.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_orga_views_review_units.py::test_bulk_tagging_post_applies_tags_and_redirects_or_renders[add]' `
    'Unit/whitebox/test_orga_views_review_units.py::test_bulk_tagging_post_applies_tags_and_redirects_or_renders[remove]' `
    'Unit/whitebox/test_orga_views_review_units.py::test_bulk_tagging_post_invalid_form' `
    'Unit/whitebox/test_orga_views_review_units.py::test_bulk_tagging_post_no_submissions_selected' `
    'Unit/whitebox/test_orga_views_review_units.py::test_bulk_tagging_post_zero_matching_submissions'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U099 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
