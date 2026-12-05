# Chạy lại các test case hộp trắng của U003 (SubmissionOrgaForm.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U003.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_submission_forms_submission_units.py::test_submission_orga_form_init_new_and_existing_branches'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U003 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
