"""Message boxes of the simplified browser tkinter.

show* dialogs are drawn over the window and return immediately. Questions such
as askyesno() would need to block the program until the user answers, which the
browser editor cannot do, so they are reported as unsupported.
"""

from . import _show_dialog, _unsupported


def showinfo(title=None, message=None, **options):
    return _show_dialog("info", title, message)


def showwarning(title=None, message=None, **options):
    return _show_dialog("warning", title, message)


def showerror(title=None, message=None, **options):
    return _show_dialog("error", title, message)


def __getattr__(name):
    if name.startswith("ask"):
        _unsupported(f"messagebox.{name}()")
    raise AttributeError(f"module 'tkinter.messagebox' has no attribute {name!r}")
