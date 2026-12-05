# Chạy lại các test case hộp trắng của U263 (ProfileView.profile_form) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U263.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U263_ProfileView_profile_form.py::test_profile_view_profile_form_passes_expected_kwargs[False-False]' `
    'Unit/bo_test_c2/test_U263_ProfileView_profile_form.py::test_profile_view_profile_form_passes_expected_kwargs[True-True]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U263 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
