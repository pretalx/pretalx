# Chạy kiểm thử tái lập cho V2-224 (BaseCfPStep.get_prev_url)
$ErrorActionPreference = 'Stop'
$root = Resolve-Path (Join-Path $PSScriptRoot '..\..')
$py = Join-Path $root '.venv\Scripts\python.exe'
Push-Location (Join-Path $root 'kiemthu_tests')
try {
    & $py -m pytest -c pytest.ini Unit_v2/bo_test_hop_den/test_V2_224_BaseCfPStep_get_prev_url.py -v --no-cov
    $env:COVERAGE_FILE = '..\.wb_cache\.coverage_V2_224'
    & $py -m pytest -c pytest.ini Unit_v2/bo_test_c2/test_V2_224_BaseCfPStep_get_prev_url.py -v --cov=pretalx --cov-branch --cov-context=test --cov-fail-under=0 --cov-report=term --cov-report=html:..\units_v2\V2-224\c2_html
    & $py ..\tools\check_unitv2_c2.py ..\.wb_cache\.coverage_V2_224 --unit V2-224
} finally {
    Pop-Location
}
