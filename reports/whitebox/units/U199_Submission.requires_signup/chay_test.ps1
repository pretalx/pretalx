# Chạy lại các test case hộp trắng của U199 (Submission.requires_signup) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U199.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_submission_models_submission_units.py::test_submission_requires_signup_branches[None-None-1-False-2-False-False]' `
    'Unit/whitebox/test_submission_models_submission_units.py::test_submission_requires_signup_branches[None-False-1-True-1-True-False]' `
    'Unit/whitebox/test_submission_models_submission_units.py::test_submission_requires_signup_branches[None-None-1-True-None-False-True]' `
    'Unit/whitebox/test_submission_models_submission_units.py::test_submission_requires_signup_branches[True-False-None-False-None-False-True]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U199 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
