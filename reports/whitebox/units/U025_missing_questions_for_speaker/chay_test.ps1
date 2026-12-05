# Chạy lại các test case hộp trắng của U025 (missing_questions_for_speaker) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U025.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_submission_domain_queries_question_units.py::test_missing_questions_for_speaker_covers_submission_and_speaker_questions' `
    'Unit/whitebox/test_submission_domain_queries_question_units.py::test_missing_questions_for_speaker_handles_empty_submissions_and_questions'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U025 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
