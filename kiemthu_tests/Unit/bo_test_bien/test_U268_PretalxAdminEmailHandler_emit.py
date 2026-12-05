# U268 (PretalxAdminEmailHandler.emit) — Bộ test Biên & Cận biên


from types import SimpleNamespace


import pytest


from django.utils.log import AdminEmailHandler


from pretalx.common.exceptions import PretalxAdminEmailHandler, PretalxCeleryExceptionReporter


@pytest.mark.parametrize('record, should_call_super', [(SimpleNamespace(request=SimpleNamespace(path='/500')), False), (SimpleNamespace(request=SimpleNamespace(path='/500/')), True), (SimpleNamespace(request=SimpleNamespace(path='/50')), True)], ids=['U268-BB-03', 'U268-BB-04', 'U268-BB-05'])
def test_pretalx_admin_email_handler_emit(mocker, record, should_call_super):
    mock_super_emit = mocker.patch.object(AdminEmailHandler, "emit", return_value="sent")
    handler = PretalxAdminEmailHandler()
    result = handler.emit(record)
    if should_call_super:
        mock_super_emit.assert_called_once_with(record)
    else:
        assert result is None
        mock_super_emit.assert_not_called()
