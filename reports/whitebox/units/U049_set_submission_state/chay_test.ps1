# Chạy lại các test case hộp trắng của U049 (set_submission_state) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U049.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_submission_domain_submission_units.py::test_set_submission_state_transitions[accepted-rejected-True-True-True-True]' `
    'Unit/whitebox/test_submission_domain_submission_units.py::test_set_submission_state_transitions[draft-submitted-False-False-False-False]' `
    'Unit/whitebox/test_submission_domain_submission_units.py::test_set_submission_state_noop_when_same_state' `
    'Unit/whitebox/test_submission_domain_submission_units.py::test_set_submission_state_raises_on_veto' `
    'Unit/whitebox/test_submission_domain_submission_units.py::test_set_submission_state_transitions[confirmed-accepted-False-True-False-True]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U049 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
