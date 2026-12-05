# Chạy lại các test case hộp trắng của U129 (CfPFlow.update_field_config) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U129.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U129_CfPFlow_update_field_config.py::test_cfp_flow_update_field_config_branches[initial_fields0-New Title-New Help-expected_field0]' `
    'Unit/bo_test_c2/test_U129_CfPFlow_update_field_config.py::test_cfp_flow_update_field_config_branches[initial_fields2-Created Label-Created Help-expected_field2]' `
    'Unit/bo_test_c2/test_U129_CfPFlow_update_field_config.py::test_cfp_flow_update_field_config_branches[initial_fields1-None-None-expected_field1]' `
    'Unit/bo_test_c2/test_U129_CfPFlow_update_field_config.py::test_cfp_flow_update_field_config_branches[initial_fields3-None-None-expected_field3]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U129 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
