# Chạy kiểm thử tái lập cho V2-314 (OutboxMailTable.value_template_role)
$ErrorActionPreference = 'Stop'
$root = Resolve-Path (Join-Path $PSScriptRoot '..\..')
$py = Join-Path $root '.venv\Scripts\python.exe'
Push-Location (Join-Path $root 'kiemthu_tests')
try {
    & $py -m pytest -c pytest.ini Unit_v2/bo_test_phan_hoach/test_V2_314_OutboxMailTable_value_template_role.py -v --no-cov
    & $py -m pytest -c pytest.ini Unit_v2/bo_test_bien/test_V2_314_OutboxMailTable_value_template_role.py -v --no-cov
    $env:COVERAGE_FILE = '..\.wb_cache\.coverage_V2_314'
    & $py -m pytest -c pytest.ini Unit_v2/bo_test_c2/test_V2_314_OutboxMailTable_value_template_role.py -v --cov=pretalx --cov-branch --cov-fail-under=0 --cov-report=term
    & $py ..\tools\check_unitv2_c2.py ..\.wb_cache\.coverage_V2_314 --unit V2-314
} finally {
    Pop-Location
}
