# Chạy lại các test case hộp trắng của U306 (SubmitterAccessCodeForm.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U306.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U306_SubmitterAccessCodeForm___init.py::test_submitter_access_code_form_init_with_instance_preserves_initial' `
    'Unit/bo_test_c2/test_U306_SubmitterAccessCodeForm___init.py::test_submitter_access_code_form_init_without_instance_generates_code[True]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U306 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
