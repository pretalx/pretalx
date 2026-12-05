# Chạy lại các test case hộp trắng của U040 (SubmitWizard.done) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U040.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U040_SubmitWizard_done.py::test_submit_wizard_done_converts_to_draft_when_limit_reached' `
    'Unit/bo_test_c2/test_U040_SubmitWizard_done.py::test_submit_wizard_done_redirects_to_incomplete_step' `
    'Unit/bo_test_c2/test_U040_SubmitWizard_done.py::test_submit_wizard_done_clears_lock_and_reraises_on_exception' `
    'Unit/bo_test_c2/test_U040_SubmitWizard_done.py::test_submit_wizard_done_redirects_on_existing_non_draft_submission' `
    'Unit/bo_test_c2/test_U040_SubmitWizard_done.py::test_submit_wizard_done_redirects_when_lock_already_held'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U040 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
