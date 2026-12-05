from pretalx.common.templatetags.rich_text import markdown_engine


def test_V2_078_C2_loop_zero_iterations_and_engine_creation():
    # Thực thi toàn bộ thân markdown_engine() + nhánh L306→L316 (thoát vòng lặp ngay)
    markdown_engine.cache_clear()
    engine = markdown_engine()
    pp = engine.preprocessors["breakless_lists"]
    assert pp.run([]) == []
    assert "<del>x</del>" in engine.reset().convert("~~x~~")


def test_V2_078_C2_all_loop_and_condition_branches():
    # Phủ đầy đủ các nhánh:
    # - L306→L307 (lặp), L306→L316 (thoát)
    # - L307→L313 (Sai) + L313→L315 (Sai): dòng văn bản thường "Para"
    # - L307→L310 (Đúng) + L310→L311 (Đúng): "- item1" (previous_was_list_item=False)
    # - L307→L310 (Đúng) + L310→L312 (Sai): "- item2" (previous_was_list_item=True)
    # - L307→L313 (Sai) + L313→L314 (Đúng): "" (dòng trống reset previous_was_list_item=False)
    # - L307→L310 (Đúng) + L310→L311 (Đúng): "* item3" (chèn lại dòng trống)
    pp = markdown_engine().preprocessors["breakless_lists"]
    result = pp.run(["Para", "- item1", "- item2", "", "* item3"])
    assert result == ["Para", "", "- item1", "- item2", "", "", "* item3"]
