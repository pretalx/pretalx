# Chạy lại các test case hộp trắng của U026 (InfoStep.done) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U026.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_cfp_flow_steps_units.py::test_info_step_done_handles_resource_formset_branches' `
    'Unit/whitebox/test_cfp_flow_steps_units.py::test_info_step_done_creating_new_submission_branches[True-False-CODE1-draft-Confirm your email]' `
    'Unit/whitebox/test_cfp_flow_steps_units.py::test_info_step_done_creating_new_submission_branches[False-False-None-submitted-Confirm your email]' `
    'Unit/whitebox/test_cfp_flow_steps_units.py::test_info_step_done_creating_new_submission_branches[True-True-None-draft-draft was saved]' `
    'Unit/whitebox/test_cfp_flow_steps_units.py::test_info_step_done_skips_invalid_resource_formset' `
    'Unit/whitebox/test_cfp_flow_steps_units.py::test_info_step_done_updating_existing_submission_branches[False-draft-True]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U026 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
