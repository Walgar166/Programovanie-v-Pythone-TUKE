"""Simplified tkinter for the in-browser editor.

Pyodide has no access to operating-system windows, so the real tkinter
(a binding to Tcl/Tk) cannot run in the browser. This module keeps the same
names and calls for the subset of widgets used in the course. Widgets only
store their state; the page draws the window from a serialized description
and sends user actions (clicks, Enter, selection) back as events.

mainloop() does not block. It ends the script with _MainloopStarted and the
window stays interactive. Code after mainloop() therefore does not run, as
in a real application until the window is closed.
"""

import json

__all__ = [
    "Tk", "Frame", "LabelFrame", "Label", "Button", "Entry", "Listbox", "Checkbutton",
    "StringVar", "IntVar", "BooleanVar", "DoubleVar", "TclError", "Event",
    "END", "INSERT", "ANCHOR", "ACTIVE", "NORMAL", "DISABLED",
    "N", "S", "E", "W", "NE", "NW", "SE", "SW", "NS", "EW", "NSEW", "CENTER",
    "LEFT", "RIGHT", "TOP", "BOTTOM", "X", "Y", "BOTH",
    "SINGLE", "BROWSE", "MULTIPLE", "EXTENDED",
]

END = "end"
INSERT = "insert"
ANCHOR = "anchor"
ACTIVE = "active"
NORMAL = "normal"
DISABLED = "disabled"
N, S, E, W = "n", "s", "e", "w"
NE, NW, SE, SW = "ne", "nw", "se", "sw"
NS, EW, NSEW, CENTER = "ns", "ew", "nsew", "center"
LEFT, RIGHT, TOP, BOTTOM = "left", "right", "top", "bottom"
X, Y, BOTH = "x", "y", "both"
SINGLE, BROWSE, MULTIPLE, EXTENDED = "single", "browse", "multiple", "extended"

# Template of the error for unsupported parts of tkinter; the page sets a localized text.
UNSUPPORTED_MESSAGE = "{name} is not supported in the online editor. Run the program locally with python."

_SUPPORTED_EVENTS = {
    "<Return>", "<KP_Enter>", "<Button-1>", "<ButtonRelease-1>", "<Double-Button-1>",
    "<<ListboxSelect>>", "<Key>", "<KeyRelease>", "<FocusIn>", "<FocusOut>",
}


class TclError(Exception):
    pass


class _MainloopStarted(BaseException):
    """Internal: stops the script at mainloop() and keeps the window open."""


class _State:
    def __init__(self):
        self.widgets = {}
        self.root = None
        self.next_id = 1
        self.timers = {}
        self.next_timer = 1
        self.dialogs = []
        self.closed = False
        self.focus = None

    def register(self, widget):
        widget_id = f"w{self.next_id}"
        self.next_id += 1
        self.widgets[widget_id] = widget
        return widget_id


_state = _State()


def _reset():
    global _state
    _state = _State()


def _unsupported(name):
    raise NotImplementedError(UNSUPPORTED_MESSAGE.format(name=name))


def _check_master(master):
    if master is None:
        if _state.root is None:
            raise RuntimeError("Too early to create widget: no default root window")
        return _state.root
    if not isinstance(master, Misc):
        raise TypeError("master must be a tkinter widget")
    return master


class Event:
    """Subset of tkinter.Event passed to bind() callbacks."""

    def __init__(self, widget, type_, keysym="", char="", x=0, y=0):
        self.widget = widget
        self.type = type_
        self.keysym = keysym
        self.char = char
        self.x = x
        self.y = y

    def __repr__(self):
        return f"<{self.type} event keysym={self.keysym!r}>"


# ---------------------------------------------------------------- variables


class Variable:
    _default = ""

    def __init__(self, master=None, value=None, name=None):
        self._value = self._default if value is None else value
        self._callbacks = []

    def get(self):
        return self._value

    def set(self, value):
        self._value = value
        for callback in list(self._callbacks):
            callback(str(id(self)), "", "write")

    def trace_add(self, mode, callback):
        self._callbacks.append(callback)
        return str(len(self._callbacks))

    def _set_from_ui(self, value):
        if self._value != value:
            self.set(value)


class StringVar(Variable):
    _default = ""

    def get(self):
        return str(self._value)


class IntVar(Variable):
    _default = 0

    def get(self):
        return int(self._value)


class DoubleVar(Variable):
    _default = 0.0

    def get(self):
        return float(self._value)


class BooleanVar(Variable):
    _default = False

    def get(self):
        return bool(self._value)


# ---------------------------------------------------------------- widgets


def _pad(value):
    if isinstance(value, (tuple, list)):
        first = value[0] if len(value) > 0 else 0
        second = value[1] if len(value) > 1 else first
        return [int(first), int(second)]
    value = int(value or 0)
    return [value, value]


def _font(value):
    if value is None:
        return None
    if isinstance(value, str):
        value = value.replace("{", "").replace("}", "").split()
    parts = list(value)
    family = str(parts[0]) if parts else "TkDefaultFont"
    size = int(parts[1]) if len(parts) > 1 and str(parts[1]).lstrip("-").isdigit() else 10
    styles = [str(part).lower() for part in parts[2:]]
    return {"family": family, "size": abs(size), "bold": "bold" in styles, "italic": "italic" in styles}


class Misc:
    _kind = "widget"

    def __init__(self, master=None, cnf=None, **options):
        if not isinstance(self, Tk):
            master = _check_master(master)
        self.master = master
        self._id = _state.register(self)
        self._children = []
        self._options = {}
        self._layout = None
        self._bindings = {}
        self._columns = {}
        self._rows = {}
        if master is not None:
            master._children.append(self)
        self.configure(**{**(cnf or {}), **options})

    # options
    def configure(self, cnf=None, **options):
        options = {**(cnf or {}), **options}
        if not options:
            return {key: (key, value) for key, value in self._options.items()}
        for key, value in options.items():
            self._set_option(key, value)
        return None

    config = configure

    def _set_option(self, key, value):
        self._options[key] = value

    def cget(self, key):
        return self._options.get(key, "")

    def __getitem__(self, key):
        return self.cget(key)

    def __setitem__(self, key, value):
        self.configure(**{key: value})

    def keys(self):
        return list(self._options)

    # geometry managers
    def grid(self, cnf=None, **options):
        options = {**(cnf or {}), **options}
        self._layout = {
            "manager": "grid",
            "row": int(options.get("row", self._next_grid_row())),
            "column": int(options.get("column", 0)),
            "rowspan": int(options.get("rowspan", 1)),
            "columnspan": int(options.get("columnspan", 1)),
            "sticky": str(options.get("sticky", "")).lower().replace(",", "").replace(" ", ""),
            "padx": _pad(options.get("padx", 0)),
            "pady": _pad(options.get("pady", 0)),
            "ipadx": int(options.get("ipadx", 0)),
            "ipady": int(options.get("ipady", 0)),
        }

    grid_configure = grid

    def _next_grid_row(self):
        rows = [child._layout["row"] + child._layout["rowspan"] for child in self.master._children
                if child is not self and child._layout and child._layout["manager"] == "grid"]
        return max(rows, default=0)

    def pack(self, cnf=None, **options):
        options = {**(cnf or {}), **options}
        self._layout = {
            "manager": "pack",
            "side": str(options.get("side", TOP)),
            "fill": str(options.get("fill", "none")),
            "expand": bool(options.get("expand", False)),
            "anchor": str(options.get("anchor", CENTER)),
            "padx": _pad(options.get("padx", 0)),
            "pady": _pad(options.get("pady", 0)),
        }

    pack_configure = pack

    def place(self, *args, **kwargs):
        _unsupported("place()")

    def grid_forget(self):
        self._layout = None

    pack_forget = grid_forget
    grid_remove = grid_forget

    def grid_info(self):
        return dict(self._layout or {})

    def columnconfigure(self, index, cnf=None, **options):
        options = {**(cnf or {}), **options}
        indexes = index if isinstance(index, (tuple, list)) else [index]
        for item in indexes:
            self._columns[int(item)] = {"weight": int(options.get("weight", 0)), "minsize": int(options.get("minsize", 0))}

    def rowconfigure(self, index, cnf=None, **options):
        options = {**(cnf or {}), **options}
        indexes = index if isinstance(index, (tuple, list)) else [index]
        for item in indexes:
            self._rows[int(item)] = {"weight": int(options.get("weight", 0)), "minsize": int(options.get("minsize", 0))}

    grid_columnconfigure = columnconfigure
    grid_rowconfigure = rowconfigure

    # events
    def bind(self, sequence=None, func=None, add=None):
        if sequence is None:
            return list(self._bindings)
        if sequence not in _SUPPORTED_EVENTS:
            _unsupported(f"bind({sequence!r})")
        if func is None:
            return self._bindings.get(sequence)
        handlers = self._bindings.setdefault(sequence, [])
        if add:
            handlers.append(func)
        else:
            handlers[:] = [func]
        return f"{self._id}{sequence}"

    def unbind(self, sequence, funcid=None):
        self._bindings.pop(sequence, None)

    def bind_all(self, sequence=None, func=None, add=None):
        return _state.root.bind(sequence, func, add)

    def event_generate(self, sequence, **kwargs):
        _fire(self, sequence, Event(self, sequence, kwargs.get("keysym", "")))

    def after(self, ms, func=None, *args):
        if func is None:
            return None
        timer_id = f"after#{_state.next_timer}"
        _state.next_timer += 1
        _state.timers[timer_id] = {"ms": max(int(ms), 0), "func": func, "args": args}
        return timer_id

    def after_idle(self, func, *args):
        return self.after(0, func, *args)

    def after_cancel(self, timer_id):
        _state.timers.pop(timer_id, None)

    # focus and misc
    def focus_set(self):
        _state.focus = self._id

    focus = focus_set
    focus_force = focus_set

    def winfo_children(self):
        return list(self._children)

    def winfo_exists(self):
        return int(self._id in _state.widgets)

    def update(self):
        pass

    update_idletasks = update

    def destroy(self):
        for child in list(self._children):
            child.destroy()
        _state.widgets.pop(self._id, None)
        if self.master is not None and self in self.master._children:
            self.master._children.remove(self)

    def _text(self):
        variable = self._options.get("textvariable")
        if isinstance(variable, Variable):
            return str(variable.get())
        return str(self._options.get("text", ""))

    def _serialize(self):
        options = self._options
        data = {
            "id": self._id,
            "kind": self._kind,
            "layout": self._layout,
            "text": self._text(),
            "font": _font(options.get("font")),
            "width": options.get("width"),
            "height": options.get("height"),
            "state": str(options.get("state", NORMAL)),
            "fg": options.get("fg") or options.get("foreground"),
            "bg": options.get("bg") or options.get("background"),
            "anchor": options.get("anchor"),
            "events": sorted(self._bindings),
        }
        if self._children:
            data["children"] = [child._serialize() for child in self._children if child._layout]
            data["columns"] = {str(key): value for key, value in self._columns.items()}
            data["rows"] = {str(key): value for key, value in self._rows.items()}
        return data

    def __str__(self):
        return f".{self._id}"


class Tk(Misc):
    _kind = "root"

    def __init__(self, screenName=None, baseName=None, className="Tk", useTk=True, sync=False, use=None):
        if _state.root is not None and not _state.closed:
            _unsupported("A second Tk() window")
        _state.root = self
        self._title = "tk"
        self._protocols = {}
        super().__init__(None)

    def title(self, string=None):
        if string is None:
            return self._title
        self._title = str(string)
        return None

    wm_title = title

    def geometry(self, new_geometry=None):
        self._geometry = new_geometry
        return new_geometry or ""

    def minsize(self, width=None, height=None):
        return None

    maxsize = minsize

    def resizable(self, width=None, height=None):
        return None

    def protocol(self, name=None, func=None):
        if func is not None:
            self._protocols[name] = func

    def iconbitmap(self, *args, **kwargs):
        return None

    def iconphoto(self, *args, **kwargs):
        return None

    def mainloop(self, n=0):
        raise _MainloopStarted()

    def quit(self):
        _state.closed = True

    def destroy(self):
        _state.closed = True
        super().destroy()

    def _serialize(self):
        data = super()._serialize()
        data["title"] = self._title
        return data


def mainloop(n=0):
    if _state.root is None:
        raise RuntimeError("mainloop() needs a Tk() window")
    _state.root.mainloop(n)


class Frame(Misc):
    _kind = "frame"


class LabelFrame(Misc):
    _kind = "labelframe"


class Label(Misc):
    _kind = "label"


class Button(Misc):
    _kind = "button"

    def invoke(self):
        command = self._options.get("command")
        if command and self._options.get("state", NORMAL) != DISABLED:
            return command()
        return None


class Checkbutton(Misc):
    _kind = "checkbutton"

    def _checked(self):
        variable = self._options.get("variable")
        on_value = self._options.get("onvalue", 1)
        return isinstance(variable, Variable) and variable.get() == on_value

    def _toggle(self, checked):
        variable = self._options.get("variable")
        if isinstance(variable, Variable):
            variable.set(self._options.get("onvalue", 1) if checked else self._options.get("offvalue", 0))

    def invoke(self):
        self._toggle(not self._checked())
        command = self._options.get("command")
        return command() if command else None

    def select(self):
        self._toggle(True)

    def deselect(self):
        self._toggle(False)

    def _serialize(self):
        data = super()._serialize()
        data["checked"] = self._checked()
        return data


class Entry(Misc):
    _kind = "entry"

    def __init__(self, master=None, cnf=None, **options):
        self._value = ""
        super().__init__(master, cnf, **options)

    def _variable(self):
        variable = self._options.get("textvariable")
        return variable if isinstance(variable, Variable) else None

    def _get_value(self):
        variable = self._variable()
        return str(variable.get()) if variable else self._value

    def _put_value(self, value):
        variable = self._variable()
        if variable:
            variable.set(value)
        else:
            self._value = value

    def _index(self, index):
        value = self._get_value()
        if index in (END, "end"):
            return len(value)
        if index in (INSERT, "insert"):
            return len(value)
        return max(0, min(int(index), len(value)))

    def get(self):
        return self._get_value()

    def insert(self, index, string):
        value = self._get_value()
        position = self._index(index)
        self._put_value(value[:position] + str(string) + value[position:])

    def delete(self, first, last=None):
        value = self._get_value()
        start = self._index(first)
        end = start + 1 if last is None else self._index(last)
        self._put_value(value[:start] + value[end:])

    def icursor(self, index):
        return None

    def select_range(self, start, end):
        return None

    selection_range = select_range

    def _serialize(self):
        data = super()._serialize()
        data["value"] = self._get_value()
        data["show"] = self._options.get("show")
        return data


class Listbox(Misc):
    _kind = "listbox"

    def __init__(self, master=None, cnf=None, **options):
        self._items = []
        self._selection = []
        super().__init__(master, cnf, **options)

    def _index(self, index, for_insert=False):
        if index in (END, "end"):
            return len(self._items) if for_insert else len(self._items) - 1
        if index in (ACTIVE, ANCHOR, "active", "anchor"):
            return self._selection[0] if self._selection else 0
        return int(index)

    def insert(self, index, *elements):
        position = self._index(index, for_insert=True)
        position = max(0, min(position, len(self._items)))
        for offset, element in enumerate(elements):
            self._items.insert(position + offset, str(element))
        self._selection = [item if item < position else item + len(elements) for item in self._selection]

    def delete(self, first, last=None):
        start = self._index(first)
        end = start if last is None else self._index(last)
        if not self._items or end < start:
            return
        start = max(start, 0)
        end = min(end, len(self._items) - 1)
        del self._items[start:end + 1]
        removed = end - start + 1
        self._selection = [item if item < start else item - removed for item in self._selection
                           if item < start or item > end]

    def get(self, first, last=None):
        if last is None:
            index = self._index(first)
            return self._items[index] if 0 <= index < len(self._items) else ""
        return tuple(self._items[self._index(first):self._index(last) + 1])

    def size(self):
        return len(self._items)

    def curselection(self):
        return tuple(self._selection)

    def selection_set(self, first, last=None):
        start = self._index(first)
        end = start if last is None else self._index(last)
        if self._options.get("selectmode", BROWSE) in (SINGLE, BROWSE):
            self._selection = []
            end = start
        for index in range(start, end + 1):
            if 0 <= index < len(self._items) and index not in self._selection:
                self._selection.append(index)
        self._selection.sort()

    select_set = selection_set

    def selection_clear(self, first, last=None):
        start = self._index(first)
        end = start if last is None else self._index(last)
        self._selection = [item for item in self._selection if not start <= item <= end]

    select_clear = selection_clear

    def selection_includes(self, index):
        return self._index(index) in self._selection

    def activate(self, index):
        return None

    def see(self, index):
        return None

    def itemconfig(self, index, cnf=None, **options):
        return None

    itemconfigure = itemconfig

    def _serialize(self):
        data = super()._serialize()
        data["items"] = list(self._items)
        data["selection"] = list(self._selection)
        data["selectmode"] = str(self._options.get("selectmode", BROWSE))
        return data


def __getattr__(name):
    if name[:1].isupper():
        _unsupported(f"tkinter.{name}")
    raise AttributeError(f"module 'tkinter' has no attribute {name!r}")


# ---------------------------------------------------------------- bridge to the page


def _fire(widget, sequence, event):
    """Calls bindings of the widget and then of the root, like Tk's bindtags."""
    for target in (widget, _state.root):
        if target is None:
            continue
        for handler in list(target._bindings.get(sequence, [])):
            if handler(event) == "break":
                return
        if target is _state.root:
            break


def _apply_ui_state(ui_state):
    for widget_id, value in ui_state.get("entries", {}).items():
        widget = _state.widgets.get(widget_id)
        if isinstance(widget, Entry):
            variable = widget._variable()
            if variable:
                variable._set_from_ui(value)
            else:
                widget._value = value
    for widget_id, selection in ui_state.get("selections", {}).items():
        widget = _state.widgets.get(widget_id)
        if isinstance(widget, Listbox):
            widget._selection = sorted(index for index in selection if 0 <= index < len(widget._items))
    if ui_state.get("focus") in _state.widgets:
        _state.focus = ui_state["focus"]


def _dispatch(event_json):
    """Applies one user action from the page; exceptions propagate to the caller."""
    event = json.loads(event_json)
    _apply_ui_state(event.get("state", {}))
    kind = event.get("kind")

    if kind == "close":
        handler = _state.root._protocols.get("WM_DELETE_WINDOW") if _state.root else None
        if handler:
            handler()
        else:
            _state.root.destroy()
        return

    if kind == "dialog":
        if _state.dialogs:
            _state.dialogs.pop(0)
        return

    if kind == "timer":
        timer = _state.timers.pop(event.get("timer"), None)
        if timer:
            timer["func"](*timer["args"])
        return

    widget = _state.widgets.get(event.get("widget"))
    if widget is None:
        return

    if kind == "click":
        _fire(widget, "<Button-1>", Event(widget, "<Button-1>"))
        if isinstance(widget, (Button, Checkbutton)) and widget._options.get("state", NORMAL) != DISABLED:
            if isinstance(widget, Checkbutton):
                widget._toggle(bool(event.get("checked")))
            command = widget._options.get("command")
            if command:
                command()
        _fire(widget, "<ButtonRelease-1>", Event(widget, "<ButtonRelease-1>"))
    elif kind == "double":
        _fire(widget, "<Double-Button-1>", Event(widget, "<Double-Button-1>"))
    elif kind == "select":
        _fire(widget, "<<ListboxSelect>>", Event(widget, "<<ListboxSelect>>"))
    elif kind == "key":
        keysym = event.get("keysym", "")
        char = event.get("char", "")
        if keysym == "Return":
            _fire(widget, "<Return>", Event(widget, "<Return>", "Return", "\r"))
        _fire(widget, "<Key>", Event(widget, "<Key>", keysym, char))
        _fire(widget, "<KeyRelease>", Event(widget, "<KeyRelease>", keysym, char))
    elif kind in ("focusin", "focusout"):
        sequence = "<FocusIn>" if kind == "focusin" else "<FocusOut>"
        _fire(widget, sequence, Event(widget, sequence))


def _serialize():
    root = _state.root
    window = None if root is None or _state.closed else root._serialize()
    return json.dumps({
        "window": window,
        "timers": [{"id": key, "ms": value["ms"]} for key, value in _state.timers.items()],
        "dialogs": list(_state.dialogs),
        "focus": _state.focus,
    }, ensure_ascii=False)


def _show_dialog(kind, title, message):
    _state.dialogs.append({"kind": kind, "title": str(title or ""), "message": str(message or "")})
    return "ok"
