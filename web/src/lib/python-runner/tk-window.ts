// Draws the window of the simplified browser tkinter (./tkinter/__init__.py)
// from its JSON description and turns user actions back into events for Python.
// DOM nodes are kept per widget id, so focus and typed text survive redraws.

import type { GuiEvent } from "./protocol";

type GridLayout = {
  manager: "grid";
  row: number;
  column: number;
  rowspan: number;
  columnspan: number;
  sticky: string;
  padx: [number, number];
  pady: [number, number];
  ipadx: number;
  ipady: number;
};

type PackLayout = {
  manager: "pack";
  side: string;
  fill: string;
  expand: boolean;
  anchor: string;
  padx: [number, number];
  pady: [number, number];
};

type WidgetSpec = {
  id: string;
  kind: "root" | "frame" | "labelframe" | "label" | "button" | "entry" | "listbox" | "checkbutton";
  layout: GridLayout | PackLayout | null;
  text: string;
  font: { family: string; size: number; bold: boolean; italic: boolean } | null;
  width?: number | string | null;
  height?: number | string | null;
  state: string;
  fg?: string | null;
  bg?: string | null;
  anchor?: string | null;
  events: string[];
  children?: WidgetSpec[];
  columns?: Record<string, { weight: number; minsize: number }>;
  rows?: Record<string, { weight: number; minsize: number }>;
  value?: string;
  show?: string | null;
  items?: string[];
  selection?: number[];
  selectmode?: string;
  checked?: boolean;
  title?: string;
};

type WindowTree = {
  window: WidgetSpec | null;
  timers: { id: string; ms: number }[];
  dialogs: { kind: string; title: string; message: string }[];
  focus: string | null;
};

export type TkWindowLabels = {
  close: string;
  ok: string;
};

const MONOSPACE = /courier|consolas|mono|fixed/i;
const POINTS_TO_PX = 4 / 3;

export class TkWindow {
  private readonly frame: HTMLElement;
  private readonly title: HTMLElement;
  private readonly body: HTMLElement;
  private readonly dialog: HTMLElement;
  private readonly nodes = new Map<string, HTMLElement>();
  private readonly listSelections = new Map<string, number[]>();
  private readonly scheduledTimers = new Map<string, number>();
  private rootElement: HTMLElement | undefined;
  private open = false;

  constructor(
    private readonly container: HTMLElement,
    private readonly labels: TkWindowLabels,
    private readonly sendEvent: (event: GuiEvent) => void,
    private readonly onClosed: () => void
  ) {
    this.frame = document.createElement("div");
    this.frame.className = "tk-window";

    const bar = document.createElement("div");
    bar.className = "tk-window__bar";
    this.title = document.createElement("span");
    this.title.className = "tk-window__title";
    const close = document.createElement("button");
    close.type = "button";
    close.className = "tk-window__close";
    close.textContent = labels.close;
    close.addEventListener("click", () => this.emit({ kind: "close" }));
    bar.append(this.title, close);

    this.body = document.createElement("div");
    this.body.className = "tk-window__body";

    this.dialog = document.createElement("div");
    this.dialog.className = "tk-window__dialog";
    this.dialog.hidden = true;

    this.frame.append(bar, this.body, this.dialog);
    this.container.replaceChildren(this.frame);
    this.container.hidden = true;
  }

  get isOpen() {
    return this.open;
  }

  /** Redraws the window from the JSON sent by Python. */
  update(json: string) {
    const tree = JSON.parse(json) as WindowTree;
    if (!tree.window) {
      this.close();
      this.onClosed();
      return;
    }

    this.open = true;
    this.container.hidden = false;
    this.title.textContent = tree.window.title ?? "tk";
    const root = this.renderWidget(tree.window);
    if (this.rootElement !== root) {
      this.rootElement = root;
      this.body.replaceChildren(root);
    }
    this.removeStale(tree.window);
    this.renderDialog(tree.dialogs);
    this.scheduleTimers(tree.timers);

    if (tree.focus) {
      const focused = this.nodes.get(tree.focus);
      const control = focused?.matches("input, button, [tabindex]") ? focused : focused?.querySelector<HTMLElement>("input, button");
      if (control && !this.frame.contains(document.activeElement)) control.focus({ preventScroll: true });
    }
  }

  /** Removes the window from the page without telling Python (used when the program stops). */
  close() {
    this.open = false;
    this.container.hidden = true;
    this.scheduledTimers.forEach((handle) => window.clearTimeout(handle));
    this.scheduledTimers.clear();
    this.nodes.clear();
    this.listSelections.clear();
    this.rootElement = undefined;
    this.body.replaceChildren();
    this.dialog.hidden = true;
  }

  private emit(partial: Omit<GuiEvent, "state">) {
    if (!this.open) return;
    this.sendEvent({ ...partial, state: this.collectState() });
  }

  private collectState(): GuiEvent["state"] {
    const entries: Record<string, string> = {};
    const selections: Record<string, number[]> = {};
    this.nodes.forEach((node, id) => {
      if (node instanceof HTMLInputElement && node.dataset.kind === "entry") entries[id] = node.value;
    });
    this.listSelections.forEach((selection, id) => {
      selections[id] = [...selection];
    });
    const active = document.activeElement as HTMLElement | null;
    const focus = active && this.frame.contains(active) ? active.closest<HTMLElement>("[data-tk-id]")?.dataset.tkId : undefined;
    return { entries, selections, focus };
  }

  // ------------------------------------------------------------ widgets

  private renderWidget(spec: WidgetSpec): HTMLElement {
    let node = this.nodes.get(spec.id);
    if (!node || node.dataset.kind !== spec.kind) {
      node = this.createNode(spec);
      this.nodes.set(spec.id, node);
    }

    this.applyCommon(node, spec);

    switch (spec.kind) {
      case "root":
      case "frame":
      case "labelframe":
        this.renderContainer(node, spec);
        break;
      case "label":
        node.textContent = spec.text;
        break;
      case "button":
        node.textContent = spec.text;
        (node as HTMLButtonElement).disabled = spec.state === "disabled";
        break;
      case "entry":
        this.renderEntry(node as HTMLInputElement, spec);
        break;
      case "listbox":
        this.renderListbox(node, spec);
        break;
      case "checkbutton":
        this.renderCheckbutton(node, spec);
        break;
    }

    return node;
  }

  private createNode(spec: WidgetSpec): HTMLElement {
    let node: HTMLElement;
    switch (spec.kind) {
      case "button": {
        const button = document.createElement("button");
        button.type = "button";
        button.addEventListener("click", () => this.emit({ kind: "click", widget: spec.id }));
        node = button;
        break;
      }
      case "entry": {
        const input = document.createElement("input");
        input.type = "text";
        input.spellcheck = false;
        input.autocomplete = "off";
        input.addEventListener("keydown", (event) => {
          if (event.key === "Enter") {
            event.preventDefault();
            this.emit({ kind: "key", widget: spec.id, keysym: "Return", char: "\r" });
          }
        });
        input.addEventListener("keyup", (event) => {
          const events = (input.dataset.events ?? "").split(" ");
          if (event.key !== "Enter" && (events.includes("<Key>") || events.includes("<KeyRelease>"))) {
            this.emit({ kind: "key", widget: spec.id, keysym: event.key, char: event.key.length === 1 ? event.key : "" });
          }
        });
        this.addFocusEvents(input, spec.id);
        node = input;
        break;
      }
      case "listbox": {
        node = document.createElement("div");
        node.setAttribute("role", "listbox");
        node.tabIndex = 0;
        this.addFocusEvents(node, spec.id);
        break;
      }
      case "checkbutton": {
        node = document.createElement("label");
        const box = document.createElement("input");
        box.type = "checkbox";
        box.addEventListener("change", () => this.emit({ kind: "click", widget: spec.id, checked: box.checked }));
        node.append(box, document.createElement("span"));
        break;
      }
      case "labelframe": {
        node = document.createElement("fieldset");
        node.append(document.createElement("legend"));
        break;
      }
      case "label":
        node = document.createElement("span");
        break;
      default:
        node = document.createElement("div");
    }

    node.dataset.kind = spec.kind;
    node.dataset.tkId = spec.id;
    node.classList.add("tk-widget", `tk-${spec.kind}`);
    return node;
  }

  private addFocusEvents(node: HTMLElement, id: string) {
    node.addEventListener("focusin", () => {
      if ((node.dataset.events ?? "").includes("<FocusIn>")) this.emit({ kind: "focusin", widget: id });
    });
    node.addEventListener("focusout", () => {
      if ((node.dataset.events ?? "").includes("<FocusOut>")) this.emit({ kind: "focusout", widget: id });
    });
  }

  private applyCommon(node: HTMLElement, spec: WidgetSpec) {
    node.dataset.events = spec.events.join(" ");
    const style = node.style;

    if (spec.font) {
      style.fontSize = `${Math.round(spec.font.size * POINTS_TO_PX)}px`;
      style.fontWeight = spec.font.bold ? "700" : "";
      style.fontStyle = spec.font.italic ? "italic" : "";
      style.fontFamily = MONOSPACE.test(spec.font.family) ? "Consolas, \"SFMono-Regular\", monospace" : "";
    } else {
      style.fontSize = style.fontWeight = style.fontStyle = style.fontFamily = "";
    }
    style.color = spec.fg ?? "";
    if (spec.kind !== "root") style.backgroundColor = spec.bg ?? "";

    const width = Number(spec.width);
    if (Number.isFinite(width) && width > 0 && ["entry", "listbox", "label", "button"].includes(spec.kind)) {
      style.width = spec.kind === "button" || spec.kind === "label" ? "" : `${width + 1}ch`;
      style.minWidth = spec.kind === "button" || spec.kind === "label" ? `${width}ch` : "";
    } else {
      style.width = style.minWidth = "";
    }

    this.applyLayout(node, spec.layout);
  }

  private applyLayout(node: HTMLElement, layout: WidgetSpec["layout"]) {
    const style = node.style;
    style.gridRow = style.gridColumn = style.justifySelf = style.alignSelf = style.flexGrow = "";
    if (!layout) return;

    const [left, right] = layout.padx;
    const [top, bottom] = layout.pady;
    style.margin = `${top}px ${right}px ${bottom}px ${left}px`;

    if (layout.manager === "grid") {
      style.gridRow = `${layout.row + 1} / span ${layout.rowspan}`;
      style.gridColumn = `${layout.column + 1} / span ${layout.columnspan}`;
      const sticky = layout.sticky;
      const horizontal = sticky.includes("e") && sticky.includes("w") ? "stretch" : sticky.includes("e") ? "end" : sticky.includes("w") ? "start" : "center";
      const vertical = sticky.includes("n") && sticky.includes("s") ? "stretch" : sticky.includes("n") ? "start" : sticky.includes("s") ? "end" : "center";
      style.justifySelf = horizontal;
      style.alignSelf = vertical;
      if (layout.ipadx || layout.ipady) style.padding = `${layout.ipady}px ${layout.ipadx}px`;
    } else {
      const fill = layout.fill;
      const horizontalPack = layout.side === "left" || layout.side === "right";
      if (horizontalPack) {
        style.alignSelf = fill === "y" || fill === "both" ? "stretch" : "center";
      } else {
        style.alignSelf = fill === "x" || fill === "both" ? "stretch" : layout.anchor.includes("w") ? "flex-start" : layout.anchor.includes("e") ? "flex-end" : "center";
      }
      style.flexGrow = layout.expand ? "1" : "";
    }
  }

  private renderContainer(node: HTMLElement, spec: WidgetSpec) {
    if (spec.kind === "labelframe") {
      const legend = node.querySelector("legend");
      if (legend) legend.textContent = spec.text;
    }

    const children = (spec.children ?? []).map((child) => this.renderWidget(child));
    const usesGrid = (spec.children ?? []).some((child) => child.layout?.manager === "grid");
    const style = node.style;

    if (usesGrid) {
      const columns = this.trackTemplate(spec.children ?? [], "column", spec.columns ?? {});
      const rows = this.trackTemplate(spec.children ?? [], "row", spec.rows ?? {});
      style.display = "grid";
      style.flexDirection = "";
      style.gridTemplateColumns = columns;
      style.gridTemplateRows = rows;
    } else {
      const sides = (spec.children ?? []).map((child) => (child.layout?.manager === "pack" ? child.layout.side : "top"));
      const horizontal = sides.length > 0 && sides.every((side) => side === "left" || side === "right");
      style.display = "flex";
      style.flexDirection = horizontal ? "row" : "column";
      style.gridTemplateColumns = style.gridTemplateRows = "";
    }

    const legend = spec.kind === "labelframe" ? node.querySelector("legend") : null;
    const ordered = legend ? [legend, ...children] : children;
    ordered.forEach((child, index) => {
      if (node.children[index] !== child) node.insertBefore(child, node.children[index] ?? null);
    });
    while (node.children.length > ordered.length) node.lastElementChild?.remove();
  }

  private trackTemplate(children: WidgetSpec[], axis: "row" | "column", config: Record<string, { weight: number; minsize: number }>) {
    let count = 0;
    for (const child of children) {
      if (child.layout?.manager !== "grid") continue;
      const end = axis === "row" ? child.layout.row + child.layout.rowspan : child.layout.column + child.layout.columnspan;
      count = Math.max(count, end);
    }
    return Array.from({ length: count }, (_, index) => {
      const track = config[String(index)];
      const min = track?.minsize ? `${track.minsize}px` : "auto";
      return track?.weight ? `minmax(${min}, ${track.weight}fr)` : min === "auto" ? "auto" : `minmax(${min}, auto)`;
    }).join(" ");
  }

  private renderEntry(input: HTMLInputElement, spec: WidgetSpec) {
    const value = spec.value ?? "";
    if (input.value !== value) input.value = value;
    input.type = spec.show ? "password" : "text";
    input.disabled = spec.state === "disabled";
    input.readOnly = spec.state === "readonly";
  }

  private renderListbox(node: HTMLElement, spec: WidgetSpec) {
    const items = spec.items ?? [];
    const selection = spec.selection ?? [];
    this.listSelections.set(spec.id, [...selection]);
    const rows = Number(spec.height) > 0 ? Number(spec.height) : 10;
    node.style.height = `calc(${rows} * 1.45em + 6px)`;

    if (node.dataset.items !== JSON.stringify(items)) {
      node.dataset.items = JSON.stringify(items);
      node.replaceChildren(
        ...items.map((item, index) => {
          const row = document.createElement("div");
          row.setAttribute("role", "option");
          row.className = "tk-listbox__row";
          row.textContent = item || " ";
          row.addEventListener("click", (event) => this.selectRow(node, spec.id, index, event));
          row.addEventListener("dblclick", () => {
            if ((node.dataset.events ?? "").includes("<Double-Button-1>")) this.emit({ kind: "double", widget: spec.id });
          });
          return row;
        })
      );
    }
    this.paintSelection(node, selection);
    node.dataset.selectmode = spec.selectmode ?? "browse";
  }

  private selectRow(node: HTMLElement, id: string, index: number, event: MouseEvent) {
    const mode = node.dataset.selectmode ?? "browse";
    let selection = this.listSelections.get(id) ?? [];
    if (mode === "multiple" || (mode === "extended" && (event.ctrlKey || event.metaKey))) {
      selection = selection.includes(index) ? selection.filter((item) => item !== index) : [...selection, index].sort((a, b) => a - b);
    } else {
      selection = [index];
    }
    this.listSelections.set(id, selection);
    this.paintSelection(node, selection);
    if ((node.dataset.events ?? "").includes("<<ListboxSelect>>")) this.emit({ kind: "select", widget: id });
  }

  private paintSelection(node: HTMLElement, selection: number[]) {
    Array.from(node.children).forEach((row, index) => {
      const selected = selection.includes(index);
      row.classList.toggle("is-selected", selected);
      row.setAttribute("aria-selected", String(selected));
    });
  }

  private renderCheckbutton(node: HTMLElement, spec: WidgetSpec) {
    const box = node.querySelector("input");
    const text = node.querySelector("span");
    if (box) {
      box.checked = Boolean(spec.checked);
      box.disabled = spec.state === "disabled";
    }
    if (text) text.textContent = spec.text;
  }

  private removeStale(root: WidgetSpec) {
    const alive = new Set<string>();
    const walk = (spec: WidgetSpec) => {
      alive.add(spec.id);
      spec.children?.forEach(walk);
    };
    walk(root);
    for (const id of [...this.nodes.keys()]) {
      if (!alive.has(id)) {
        this.nodes.get(id)?.remove();
        this.nodes.delete(id);
        this.listSelections.delete(id);
      }
    }
  }

  // ------------------------------------------------------------ dialogs and timers

  private renderDialog(dialogs: WindowTree["dialogs"]) {
    const current = dialogs[0];
    if (!current) {
      this.dialog.hidden = true;
      this.dialog.replaceChildren();
      return;
    }

    const panel = document.createElement("div");
    panel.className = `tk-window__message tk-window__message--${current.kind}`;
    panel.setAttribute("role", "alertdialog");
    const heading = document.createElement("strong");
    heading.textContent = current.title;
    const text = document.createElement("p");
    text.textContent = current.message;
    const ok = document.createElement("button");
    ok.type = "button";
    ok.textContent = this.labels.ok;
    ok.addEventListener("click", () => this.emit({ kind: "dialog" }));
    panel.append(heading, text, ok);
    this.dialog.replaceChildren(panel);
    this.dialog.hidden = false;
    ok.focus({ preventScroll: true });
  }

  private scheduleTimers(timers: WindowTree["timers"]) {
    const pending = new Set(timers.map((timer) => timer.id));
    for (const [id, handle] of this.scheduledTimers) {
      if (!pending.has(id)) {
        window.clearTimeout(handle);
        this.scheduledTimers.delete(id);
      }
    }
    for (const timer of timers) {
      if (this.scheduledTimers.has(timer.id)) continue;
      const handle = window.setTimeout(() => {
        this.scheduledTimers.delete(timer.id);
        this.emit({ kind: "timer", timer: timer.id });
      }, timer.ms);
      this.scheduledTimers.set(timer.id, handle);
    }
  }
}
