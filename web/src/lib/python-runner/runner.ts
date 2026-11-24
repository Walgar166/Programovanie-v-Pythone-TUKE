// Page-side client of the Pyodide worker. One interpreter is shared by all
// editors on a page and is downloaded lazily, only when a student first needs it.

import type { GuiEvent, RunMessages, RunnerRequest, RunnerResponse } from "./protocol";

/** Pinned Pyodide release (Python 3.14). Change only together with a manual check of the exercises. */
export const PYODIDE_VERSION = "314.0.7";
const PYODIDE_INDEX_URL = `https://cdn.jsdelivr.net/pyodide/v${PYODIDE_VERSION}/full/`;

export type RunnerState = "idle" | "loading" | "ready" | "running" | "error";

export type RunHandlers = {
  onOutput: (stream: "stdout" | "stderr", text: string) => void;
  onTruncated: () => void;
  /** JSON description of the tkinter window (only for programs that reach mainloop()). */
  onGui?: (tree: string) => void;
  /** The window was closed because the worker stopped or another program started. */
  onGuiClosed?: () => void;
};

export type RunResult =
  | { status: "ok" | "error" | "gui" }
  | { status: "stopped" }
  | { status: "unavailable"; message: string };

type ActiveRun = {
  id: number;
  owner: string;
  handlers: RunHandlers;
  resolve: (result: RunResult) => void;
};

/** A program whose tkinter window stays open after the script reached mainloop(). */
type GuiSession = {
  id: number;
  owner: string;
  handlers: RunHandlers;
};

class PythonRunner extends EventTarget {
  private worker: Worker | undefined;
  private readyPromise: Promise<void> | undefined;
  private activeRun: ActiveRun | undefined;
  private guiSession: GuiSession | undefined;
  private nextRunId = 1;
  private currentState: RunnerState = "idle";

  get state() {
    return this.currentState;
  }

  /** Identifier of the editor whose program is currently running. */
  get activeOwner() {
    return this.activeRun?.owner;
  }

  /** Starts downloading the interpreter in the background without running anything. */
  preload() {
    void this.ensureReady().catch(() => undefined);
  }

  async run(
    owner: string,
    code: string,
    messages: RunMessages,
    files: Record<string, string>,
    handlers: RunHandlers
  ): Promise<RunResult> {
    if (this.activeRun) return { status: "unavailable", message: "busy" };
    // One interpreter means one open window: a new run closes the previous one.
    this.closeGuiSession();

    try {
      await this.ensureReady();
    } catch (error) {
      return { status: "unavailable", message: error instanceof Error ? error.message : String(error) };
    }

    if (this.activeRun || !this.worker) return { status: "unavailable", message: "busy" };

    return new Promise<RunResult>((resolve) => {
      const id = this.nextRunId++;
      this.activeRun = { id, owner, handlers, resolve };
      this.setState("running");
      this.send({ type: "run", id, code, messages, files });
    });
  }

  /** Sends a user action from the open window of the given editor to Python. */
  sendGuiEvent(owner: string, event: GuiEvent) {
    const session = this.guiSession;
    if (!session || session.owner !== owner || this.activeRun) return;
    this.send({ type: "gui-event", id: session.id, event });
  }

  /** Called by the editor when Python reports that its window was closed. */
  releaseGui(owner: string) {
    if (this.guiSession?.owner === owner) this.guiSession = undefined;
  }

  private closeGuiSession() {
    const session = this.guiSession;
    this.guiSession = undefined;
    session?.handlers.onGuiClosed?.();
  }

  /** Terminates the worker. This is the only reliable way to interrupt an endless loop without cross-origin isolation. */
  stop() {
    this.closeGuiSession();
    const run = this.activeRun;
    this.worker?.terminate();
    this.worker = undefined;
    this.readyPromise = undefined;
    this.activeRun = undefined;
    this.setState("idle");
    run?.resolve({ status: "stopped" });
  }

  private ensureReady() {
    if (this.readyPromise) return this.readyPromise;

    this.setState("loading");
    const worker = new Worker(new URL("./worker.ts", import.meta.url), { type: "module" });
    this.worker = worker;

    this.readyPromise = new Promise<void>((resolve, reject) => {
      worker.addEventListener("message", (event: MessageEvent<RunnerResponse>) => {
        const message = event.data;

        if (message.type === "ready") {
          this.setState("ready");
          resolve();
          return;
        }

        if (message.type === "init-error") {
          this.failInit(worker, message.message, reject);
          return;
        }

        this.handleRunMessage(message);
      });

      worker.addEventListener("error", (event) => {
        this.failInit(worker, event.message || "Worker error", reject);
      });
    });

    this.send({ type: "init", indexURL: PYODIDE_INDEX_URL });
    return this.readyPromise;
  }

  private failInit(worker: Worker, message: string, reject: (error: Error) => void) {
    worker.terminate();
    if (this.worker === worker) {
      this.worker = undefined;
      this.readyPromise = undefined;
    }
    this.setState("error");
    reject(new Error(message));
  }

  private handleRunMessage(message: RunnerResponse) {
    if (!("id" in message)) return;
    const run = this.activeRun?.id === message.id ? this.activeRun : undefined;
    const target = run ?? (this.guiSession?.id === message.id ? this.guiSession : undefined);
    if (!target) return;

    if (message.type === "output") target.handlers.onOutput(message.stream, message.text);
    if (message.type === "truncated") target.handlers.onTruncated();
    if (message.type === "gui") target.handlers.onGui?.(message.tree);
    if (message.type === "done" && run) {
      this.activeRun = undefined;
      if (message.status === "gui") this.guiSession = { id: run.id, owner: run.owner, handlers: run.handlers };
      this.setState("ready");
      run.resolve({ status: message.status });
    }
  }

  private send(message: RunnerRequest) {
    this.worker?.postMessage(message);
  }

  private setState(state: RunnerState) {
    this.currentState = state;
    this.dispatchEvent(new CustomEvent<RunnerState>("statechange", { detail: state }));
  }
}

let sharedRunner: PythonRunner | undefined;

/** Returns the single runner instance shared by all editors on the page. */
export function getPythonRunner() {
  sharedRunner ??= new PythonRunner();
  return sharedRunner;
}

export type { PythonRunner };
