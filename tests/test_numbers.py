"""Numbers keep the user's decimal point after LC_NUMERIC becomes "C" for libmpv."""

import locale

from app import numbers


def test_decimal_point_outlives_c_locale(monkeypatch):
    monkeypatch.setattr(numbers, "_decimal_point", numbers._decimal_point)
    with monkeypatch.context() as patch:
        patch.setattr(locale, "localeconv", lambda: {"decimal_point": ","})
        numbers.remember_decimal_point()
    assert numbers.format_decimal(1.0) == "1,0"
    assert numbers.format_decimal(0.96) == "1,0"
