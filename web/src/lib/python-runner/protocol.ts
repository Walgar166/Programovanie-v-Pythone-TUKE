// Messages exchanged between the page (runner.ts) and the Pyodide Web Worker (worker.ts).

/** Localized texts the Python side prints for unsupported features. */
export type RunMessages = {
  /** Error raised by input(). */
  input: string;
  /** Error raised by unsupported tkinter features; `{name}` is replaced by the feature. */
  tkUnsupported: string;
  /** Printed by breakpoint(); `{line}` and `{function}` are replaced. */
  breakpoint: string;
  /** Printed when a package imported by the program (e.g. httpx) cannot be downloaded. */
  packageError: string;
};

/** A user action in the simplified tkinter window, together with the current widget values. */
export type GuiEvent = {
  kind: "click" | "double" | "select" | "key" | "focusin" | "focusout" | "close" | "dialog" | "timer";
  widget?: string;
  keysym?: string;
  char?: string;
  checked?: boolean;
  timer?: string;
  state: {
    entries: Record<string, string>;
    selections: Record<string, number[]>;
    focus?: string;
  };
};

export type RunnerRequest =
  | { type: "init"; indexURL: string }
  | {
      type: "run";
      id: number;
      code: string;
      messages: RunMessages;
      /** Test files recreated in the working directory before the run: relative path -> text content. */
      files: Record<string, string>;
    }
  | { type: "gui-event"; id: number; event: GuiEvent };

/** Result of a run: "gui" means the program reached mainloop() and its window stays open. */
export type RunStatus = "ok" | "error" | "gui";

export type RunnerResponse =
  | { type: "ready"; pythonVersion: string }
  | { type: "init-error"; message: string }
  | { type: "output"; id: number; stream: "stdout" | "stderr"; text: string }
  | { type: "truncated"; id: number }
  | { type: "done"; id: number; status: RunStatus }
  /** JSON description of the tkinter window, sent after mainloop() and after every handled event. */
  | { type: "gui"; id: number; tree: string };

/** Maximum number of output characters forwarded from one run. Protects the page from runaway print loops. */
export const OUTPUT_LIMIT = 200_000;
