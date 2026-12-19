from gold import report


def test_target_not_reached():
    lines = report(792.82, 1111, 777, 850, 10)
    assert any("57.18" in line for line in lines)
    assert any("7770.00" in line for line in lines)


def test_target_reached():
    lines = report(860, None, None, 850, 10)
    assert any("reached" in line and "not" not in line for line in lines)
