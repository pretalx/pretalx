# Chạy lại các test case hộp trắng của U165 (custom_domain_points_to_site) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U165.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U165_custom_domain_points_to_site.py::test_custom_domain_points_to_site_compares_canonical_and_ips[custom_resolution0-site_resolution0-True]' `
    'Unit/bo_test_c2/test_U165_custom_domain_points_to_site.py::test_custom_domain_points_to_site_short_circuits' `
    'Unit/bo_test_c2/test_U165_custom_domain_points_to_site.py::test_custom_domain_points_to_site_handles_unresolvable_custom_host'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U165 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
