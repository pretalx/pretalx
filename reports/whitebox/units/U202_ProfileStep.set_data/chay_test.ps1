# Chạy lại các test case hộp trắng của U202 (ProfileStep.set_data) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U202.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U202_ProfileStep_set_data.py::test_profile_step_set_data_persists_non_keep_avatar_action[request_obj2-None]' `
    'Unit/bo_test_c2/test_U202_ProfileStep_set_data.py::test_profile_step_set_data_persists_non_keep_avatar_action[None-None]' `
    'Unit/bo_test_c2/test_U202_ProfileStep_set_data.py::test_profile_step_set_data_persists_non_keep_avatar_action[request_obj4-upload]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U202 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
