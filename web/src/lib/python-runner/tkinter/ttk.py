"""ttk widgets of the simplified browser tkinter: same behaviour as the classic widgets."""

from . import Button, Checkbutton, Entry, Frame, Label, LabelFrame, _unsupported

__all__ = ["Button", "Checkbutton", "Entry", "Frame", "Label", "LabelFrame", "Labelframe"]

Labelframe = LabelFrame


def __getattr__(name):
    if name[:1].isupper():
        _unsupported(f"tkinter.ttk.{name}")
    raise AttributeError(f"module 'tkinter.ttk' has no attribute {name!r}")
