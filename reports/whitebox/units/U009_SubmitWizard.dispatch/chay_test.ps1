# Chạy lại các test case hộp trắng của U009 (SubmitWizard.dispatch) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U009.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U009_SubmitWizard_dispatch.py::test_submit_wizard_dispatch_post_draft_valid_calls_done_with_subset' `
    'Unit/bo_test_c2/test_U009_SubmitWizard_dispatch.py::test_submit_wizard_dispatch_blocked_by_submission_limit' `
    'Unit/bo_test_c2/test_U009_SubmitWizard_dispatch.py::test_submit_wizard_dispatch_raises_404_when_step_not_found_after_prior' `
    'Unit/bo_test_c2/test_U009_SubmitWizard_dispatch.py::test_submit_wizard_dispatch_closed_without_valid_access_code' `
    'Unit/bo_test_c2/test_U009_SubmitWizard_dispatch.py::test_submit_wizard_dispatch_get_sets_csp_update' `
    'Unit/bo_test_c2/test_U009_SubmitWizard_dispatch.py::test_submit_wizard_dispatch_post_draft_invalid_step_returns_result' `
    'Unit/bo_test_c2/test_U009_SubmitWizard_dispatch.py::test_submit_wizard_dispatch_post_final_step_calls_done'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U009 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
