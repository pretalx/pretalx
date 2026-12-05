# Chạy lại các test case hộp trắng của U038 (Submission.editable) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U038.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_submission_models_submission_units.py::test_submission_editable_draft_branches[deadline_delta0-None-False-False-True]' `
    'Unit/whitebox/test_submission_models_submission_units.py::test_submission_editable_non_draft_branches[accepted-True-deadline_delta5-None-True]' `
    'Unit/whitebox/test_submission_models_submission_units.py::test_submission_editable_draft_branches[deadline_delta3-access_code3-True-False-False]' `
    'Unit/whitebox/test_submission_models_submission_units.py::test_submission_editable_draft_branches[deadline_delta4-None-False-True-False]' `
    'Unit/whitebox/test_submission_models_submission_units.py::test_submission_editable_non_draft_branches[submitted-False-deadline_delta0-None-False]' `
    'Unit/whitebox/test_submission_models_submission_units.py::test_submission_editable_non_draft_branches[submitted-True-deadline_delta1-None-True]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U038 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
