# Chạy lại các test case hộp trắng của U193 (get_client_ip) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U193.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U193_get_client_ip.py::test_get_client_ip_branches[2-1.1.1.1, 2.2.2.2, 3.3.3.3-9.9.9.9-2.2.2.2]' `
    'Unit/bo_test_c2/test_U193_get_client_ip.py::test_get_client_ip_branches[0-1.1.1.1, 2.2.2.2-9.9.9.9-9.9.9.9]' `
    'Unit/bo_test_c2/test_U193_get_client_ip.py::test_get_client_ip_branches[1-None-9.9.9.9-9.9.9.9]' `
    'Unit/bo_test_c2/test_U193_get_client_ip.py::test_get_client_ip_branches[2-1.1.1.1-9.9.9.9-9.9.9.9]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U193 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
