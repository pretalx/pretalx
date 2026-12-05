from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.common.tables.columns import FunctionOrderMixin


def test_c2_l97_zero_iterations():
    """Nhánh L97->L103 (thoát vòng lặp 0 lần): order_function_lookup rỗng."""
    obj = SimpleNamespace(order_function_lookup={})
    qs = MagicMock()
    result_qs, order_keys = FunctionOrderMixin.apply_function_ordering(obj, qs, False)
    assert result_qs is qs
    assert order_keys == []
    qs.annotate.assert_not_called()


def test_c2_l100_false_ascending_single_iteration():
    """Nhánh L97->L98 (lặp 1 lần) và L100->L102 (Sai): descending=False."""
    fn = object()
    obj = SimpleNamespace(order_function_lookup={"track__name": fn})
    qs1 = MagicMock()
    qs2 = MagicMock()
    qs1.annotate.return_value = qs2

    result_qs, order_keys = FunctionOrderMixin.apply_function_ordering(obj, qs1, False)

    assert result_qs is qs2
    assert order_keys == ["_sort_track_name"]
    qs1.annotate.assert_called_once_with(_sort_track_name=fn)


def test_c2_l100_true_descending_multiple_iterations():
    """Nhánh L97->L98 (lặp 2 lần) và L100->L101 (Đúng): descending=True."""
    fn1, fn2 = object(), object()
    obj = SimpleNamespace(order_function_lookup={"a": fn1, "b__c": fn2})
    qs0 = MagicMock()
    qs1 = MagicMock()
    qs2 = MagicMock()
    qs0.annotate.return_value = qs1
    qs1.annotate.return_value = qs2

    result_qs, order_keys = FunctionOrderMixin.apply_function_ordering(obj, qs0, True)

    assert result_qs is qs2
    assert order_keys == ["-_sort_a", "-_sort_b_c"]
    qs0.annotate.assert_called_once_with(_sort_a=fn1)
    qs1.annotate.assert_called_once_with(_sort_b_c=fn2)
