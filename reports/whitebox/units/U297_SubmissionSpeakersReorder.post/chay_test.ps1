# Chạy lại các test case hộp trắng của U297 (SubmissionSpeakersReorder.post) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U297.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U297_SubmissionSpeakersReorder_post.py::test_submission_speakers_reorder_post_empty_order' `
    'Unit/bo_test_c2/test_U297_SubmissionSpeakersReorder_post.py::test_submission_speakers_reorder_post_success'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U297 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
