# Chạy lại các test case hộp trắng của U298 (set_verification_state) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U298.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_person_domain_verification_units.py::test_set_verification_state_returns_early_when_unchanged' `
    'Unit/whitebox/test_person_domain_verification_units.py::test_set_verification_state_rejects_invalid_state' `
    'Unit/whitebox/test_person_domain_verification_units.py::test_set_verification_state_updates_and_logs[unverified-verified]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U298 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
