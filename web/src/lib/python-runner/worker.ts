// Web Worker that owns the Pyodide interpreter (CPython compiled to WebAssembly).
// Running Python off the main thread keeps the page responsive; an endless loop
// can be stopped by terminating this worker from runner.ts.

import { OUTPUT_LIMIT, type GuiEvent, type RunMessages, type RunnerRequest, type RunnerResponse, type RunStatus } from "./protocol";
import tkinterInit from "./tkinter/__init__.py?raw";
import tkinterMessagebox from "./tkinter/messagebox.py?raw";
import tkinterTtk from "./tkinter/ttk.py?raw";

type StreamHandler = { write: (buffer: Uint8Array) => number; isatty?: boolean };

type PyProxyFunction = ((...args: unknown[]) => unknown) & { destroy?: () => void };

type PyodideInterface = {
  version: string;
  runPython: (code: string) => unknown;
  globals: { get: (name: string) => unknown };
  loadPackagesFromImports: (
    code: string,
    options: { messageCallback: (message: string) => void; errorCallback: (message: string) => void }
  ) => Promise<unknown>;
  FS: { mkdirTree: (path: string) => void; writeFile: (path: string, data: string) => void };
  setStdout: (options: StreamHandler) => void;
  setStderr: (options: StreamHandler) => void;
};

type PyodideModule = {
  loadPyodide: (options: { indexURL: string }) => Promise<PyodideInterface>;
};

// The project compiles with the DOM lib; describe only the worker scope API used here.
type WorkerScope = {
  postMessage: (message: RunnerResponse) => void;
  addEventListener: (type: "message", listener: (event: MessageEvent<RunnerRequest>) => void) => void;
};

const scope = self as unknown as WorkerScope;

// The simplified tkinter for the browser (./tkinter/) is installed ahead of the
// standard library, so "import tkinter" in student code loads it.
const SHIM_DIR = "/home/pyodide/shim";
const SHIM_FILES: Record<string, string> = {
  "tkinter/__init__.py": tkinterInit,
  "tkinter/messagebox.py": tkinterMessagebox,
  "tkinter/ttk.py": tkinterTtk
};

// Runs one student program in a fresh `__main__` namespace and prints the
// traceback without the frame of this helper, so the output looks like `python main.py`.
// Before every run the working directory of Pyodide's in-memory file system is
// recreated from the exercise's test files, so programs that move or create files
// always start from the same state and never touch the student's real disk.
const RUN_HELPER = `
import json
import linecache
import os
import shutil
import sys
import traceback
import types

FILENAME = "main.py"
WORKSPACE = "/home/pyodide/workspace"
sys.path.insert(0, "${SHIM_DIR}")
# Like "python main.py" in a project folder: modules next to the program can be imported.
sys.path.insert(0, WORKSPACE)


def _prepare_workspace(files_json):
    os.chdir("/")
    shutil.rmtree(WORKSPACE, ignore_errors=True)
    os.makedirs(WORKSPACE)
    for relative_path, content in json.loads(files_json).items():
        path = os.path.join(WORKSPACE, relative_path)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as file:
            file.write(content)
    os.chdir(WORKSPACE)
    sys.argv = [FILENAME]
    # Project modules imported by a previous run are loaded again from the fresh files.
    for name, module in list(sys.modules.items()):
        if (getattr(module, "__file__", None) or "").startswith(WORKSPACE):
            del sys.modules[name]


def _is_student_frame(frame):
    return frame.filename == FILENAME or frame.filename.startswith(WORKSPACE)


def _print_traceback(error):
    report = traceback.TracebackException.from_exception(error)
    report.stack = traceback.StackSummary.from_list(
        [frame for frame in report.stack if _is_student_frame(frame)]
    )
    print("".join(report.format()), end="", file=sys.stderr)


def _make_breakpoint(message):
    # The editor cannot pause and wait for pdb commands, so breakpoint() reports
    # where it would stop and the local variables at that point, then continues.
    def _breakpoint(*args, **kwargs):
        frame = sys._getframe(1)
        sys.stdout.flush()
        print(message.format(line=frame.f_lineno, function=frame.f_code.co_name))
        for name, value in frame.f_locals.items():
            if not name.startswith("__"):
                print(f"    {name} = {value!r}")

    return _breakpoint


def _reset_tkinter(messages):
    import tkinter

    tkinter._reset()
    tkinter.UNSUPPORTED_MESSAGE = messages["tkUnsupported"]


def _course_run(source, messages_json, files_json):
    messages = json.loads(messages_json)

    def _input(prompt=""):
        raise RuntimeError(messages["input"])

    _prepare_workspace(files_json)
    _reset_tkinter(messages)
    sys.breakpointhook = _make_breakpoint(messages["breakpoint"])
    # Lets tracebacks show the offending source lines, as with a real file.
    linecache.cache[FILENAME] = (len(source), None, source.splitlines(True), FILENAME)
    # A real __main__ module, so tools that look it up (unittest.main(), dataclasses) find the program.
    module = types.ModuleType("__main__")
    module.__file__ = FILENAME
    module.__dict__["input"] = _input
    original_main = sys.modules.get("__main__")
    sys.modules["__main__"] = module
    try:
        code = compile(source, FILENAME, "exec")
        exec(code, module.__dict__)
    except SystemExit as error:
        # Same as the python command: a text code is printed, a non-zero number only fails the run.
        sys.stdout.flush()
        if error.code is None or error.code == 0:
            return "ok"
        if not isinstance(error.code, int):
            print(error.code, file=sys.stderr)
        return "error"
    except BaseException as error:
        sys.stdout.flush()
        if type(error).__name__ == "_MainloopStarted":
            return "gui"
        _print_traceback(error)
        return "error"
    finally:
        sys.modules["__main__"] = original_main
        sys.stdout.flush()
        sys.stderr.flush()
    return "ok"


def _course_gui_tree():
    import tkinter

    return tkinter._serialize()


def _course_gui_event(event_json):
    import tkinter

    try:
        tkinter._dispatch(event_json)
    except BaseException as error:
        # Like Tk: an exception in a callback is reported and the window keeps running.
        sys.stdout.flush()
        print("Exception in Tkinter callback", file=sys.stderr)
        _print_traceback(error)
    finally:
        sys.stdout.flush()
        sys.stderr.flush()
    return tkinter._serialize()
`;

let pyodide: PyodideInterface | undefined;
let runProgram: PyProxyFunction | undefined;
let guiTree: PyProxyFunction | undefined;
let guiEvent: PyProxyFunction | undefined;
let currentRunId = 0;
let forwardedChars = 0;
let truncated = false;

function post(message: RunnerResponse) {
  scope.postMessage(message);
}

function streamHandler(stream: "stdout" | "stderr"): StreamHandler {
  const decoder = new TextDecoder();

  return {
    isatty: false,
    write(buffer) {
      if (truncated) return buffer.length;

      let text = decoder.decode(buffer, { stream: true });
      const remaining = OUTPUT_LIMIT - forwardedChars;
      if (text.length > remaining) {
        text = text.slice(0, remaining);
        truncated = true;
      }

      forwardedChars += text.length;
      if (text) post({ type: "output", id: currentRunId, stream, text });
      if (truncated) post({ type: "truncated", id: currentRunId });
      return buffer.length;
    }
  };
}

async function init(indexURL: string) {
  try {
    const module = (await import(/* @vite-ignore */ `${indexURL}pyodide.mjs`)) as PyodideModule;
    pyodide = await module.loadPyodide({ indexURL });
    pyodide.setStdout(streamHandler("stdout"));
    pyodide.setStderr(streamHandler("stderr"));
    for (const [path, content] of Object.entries(SHIM_FILES)) {
      const fullPath = `${SHIM_DIR}/${path}`;
      pyodide.FS.mkdirTree(fullPath.slice(0, fullPath.lastIndexOf("/")));
      pyodide.FS.writeFile(fullPath, content);
    }
    pyodide.runPython(RUN_HELPER);
    runProgram = pyodide.globals.get("_course_run") as PyProxyFunction;
    guiTree = pyodide.globals.get("_course_gui_tree") as PyProxyFunction;
    guiEvent = pyodide.globals.get("_course_gui_event") as PyProxyFunction;

    const pythonVersion = String(pyodide.runPython("import sys; sys.version.split()[0]"));
    post({ type: "ready", pythonVersion });
  } catch (error) {
    post({ type: "init-error", message: error instanceof Error ? error.message : String(error) });
  }
}

function beginOutput(id: number) {
  currentRunId = id;
  forwardedChars = 0;
  truncated = false;
}

// Packages that are part of the Pyodide distribution (e.g. httpx in Exercise 05) are
// downloaded from the same CDN the first time a program imports them.
async function loadImportedPackages(code: string, messages: RunMessages) {
  if (!pyodide) return;

  const failures: string[] = [];
  try {
    await pyodide.loadPackagesFromImports(code, {
      messageCallback: () => {},
      errorCallback: (message) => failures.push(message)
    });
  } catch (error) {
    failures.push(error instanceof Error ? error.message : String(error));
  }
  if (failures.length > 0) {
    post({ type: "output", id: currentRunId, stream: "stderr", text: `${messages.packageError}\n` });
  }
}

async function run(id: number, code: string, messages: RunMessages, files: Record<string, string>) {
  if (!runProgram) {
    post({ type: "done", id, status: "error" });
    return;
  }

  beginOutput(id);
  await loadImportedPackages(code, messages);
  let status: RunStatus = "error";
  try {
    status = String(runProgram(code, JSON.stringify(messages), JSON.stringify(files))) as RunStatus;
  } catch (error) {
    // Errors are normally printed by the Python helper; this is a last-resort fallback.
    post({ type: "output", id, stream: "stderr", text: `${error instanceof Error ? error.message : String(error)}\n` });
  }

  if (status === "gui" && guiTree) post({ type: "gui", id, tree: String(guiTree()) });
  post({ type: "done", id, status });
}

function handleGuiEvent(id: number, event: GuiEvent) {
  if (!guiEvent || id !== currentRunId) return;
  // Output of callbacks continues in the same output area, with the same size limit.
  post({ type: "gui", id, tree: String(guiEvent(JSON.stringify(event))) });
}

scope.addEventListener("message", (event) => {
  const message = event.data;
  if (message.type === "init") void init(message.indexURL);
  if (message.type === "run") void run(message.id, message.code, message.messages, message.files);
  if (message.type === "gui-event") handleGuiEvent(message.id, message.event);
});
