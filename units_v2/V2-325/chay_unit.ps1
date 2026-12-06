# Chạy kiểm thử tái lập cho V2-325 (ResetView.get_success_url)
$ErrorActionPreference = 'Stop'
$root = Resolve-Path (Join-Path $PSScriptRoot '..\..')
$py = Join-Path $root '.venv\Scripts\python.exe'
Push-Location (Join-Path $root 'kiemthu_tests')
try {
    & $py -m pytest -c pytest.ini Unit_v2/bo_test_hop_den/test_V2_325_ResetView_get_success_url.py -v --no-cov
    $env:COVERAGE_FILE = '..\.wb_cache\.coverage_V2_325'
    & $py -m pytest -c pytest.ini Unit_v2/bo_test_c2/test_V2_325_ResetView_get_success_url.py -v --cov=pretalx --cov-branch --cov-context=test --cov-fail-under=0 --cov-report=term --cov-report=html:..\units_v2\V2-325\c2_html
    & $py ..\tools\check_unitv2_c2.py ..\.wb_cache\.coverage_V2_325 --unit V2-325
} finally {
    Pop-Location
}
