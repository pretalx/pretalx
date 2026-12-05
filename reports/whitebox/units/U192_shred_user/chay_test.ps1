# Chạy lại các test case hộp trắng của U192 (shred_user) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U192.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_person_domain_user_units.py::test_shred_user_deletes_actions_files_review_answers_feedback_and_user' `
    'Unit/whitebox/test_person_domain_user_units.py::test_shred_user_raises_when_user_has_linked_records[False-False-False-True]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U192 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
