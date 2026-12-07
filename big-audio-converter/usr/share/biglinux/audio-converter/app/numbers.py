"""Numbers in the user's notation while the process keeps LC_NUMERIC at "C".

libmpv returns no handle under another numeric locale, so main.py sets "C"
before python-mpv loads; numbers shown to the user take the decimal point read
before that.
"""

import locale

_decimal_point = "."


def remember_decimal_point():
    """Read the user's decimal point; call while LC_NUMERIC is still theirs."""
    global _decimal_point
    _decimal_point = locale.localeconv()["decimal_point"]


def format_decimal(value):
    """`value` with one decimal and the user's decimal point."""
    return f"{value:.1f}".replace(".", _decimal_point)
