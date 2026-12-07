import { spawnSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { exercises } from "../shared/exercises";
import { presentations } from "../shared/presentations";
import { weeks } from "../shared/weeks";

type PythonCommand = {
  command: string;
  args: string[];
};

const errors: string[] = [];
const warnings: string[] = [];

const TKINTER_SHIM_DIR = path.join(process.cwd(), "web", "src", "lib", "python-runner");

// Exit code of PLAYGROUND_RUNNER when the code imports a third-party package (e.g. httpx)
// that the local Python does not have; the editor downloads it from Pyodide instead.
const MISSING_PACKAGE_EXIT_CODE = 3;

// Runs a file as __main__ with the editor's tkinter first on sys.path; reaching mainloop() is a success.
const PLAYGROUND_RUNNER = [
  "import os",
  "import runpy",
  "import sys",
  "shim, path = sys.argv[1], sys.argv[2]",
  "sys.path.insert(0, shim)",
  "sys.path.insert(0, os.getcwd())",
  "sys.argv = [path]",
  "try:",
  "    runpy.run_path(path, run_name='__main__')",
  "except ModuleNotFoundError as error:",
  "    top = (error.name or '').split('.')[0]",
  "    local = os.path.exists(top) or os.path.exists(top + '.py')",
  "    if not top or top in sys.stdlib_module_names or local:",
  "        raise",
  "    print(top)",
  `    sys.exit(${MISSING_PACKAGE_EXIT_CODE})`,
  "except BaseException as error:",
  "    if type(error).__name__ != '_MainloopStarted':",
  "        raise"
].join("\n");

validateWeeks();
validatePresentations();
validateExercises();
validatePythonExampleFiles();

for (const warning of warnings) {
  console.warn(`warning: ${warning}`);
}

if (errors.length > 0) {
  for (const error of errors) {
    console.error(`error: ${error}`);
  }
  process.exit(1);
}

console.log(`Validácia prešla: ${weeks.length} týždňov, ${presentations.length} PPTX prednášok, ${exercises.length} cvičení.`);

function validateWeeks() {
  const numbers = new Set<number>();
  const slugs = new Set<string>();

  if (weeks.length !== 10) {
    errors.push(`Očakáva sa 10 týždňov, nájdené: ${weeks.length}`);
  }

  for (const week of weeks) {
    if (numbers.has(week.number)) errors.push(`Duplicitné číslo týždňa: ${week.number}`);
    numbers.add(week.number);

    if (slugs.has(week.slug)) errors.push(`Duplicitný slug týždňa: ${week.slug}`);
    slugs.add(week.slug);

    if (!/^\d{2}-[a-z0-9-]+$/.test(week.slug)) {
      errors.push(`Slug týždňa ${week.number} nemá formát 01-nazov: ${week.slug}`);
    }

    const folder = path.join(process.cwd(), week.folder);
    if (!fs.existsSync(folder)) {
      errors.push(`Chýba adresár ${folder}`);
      continue;
    }

    for (const fileName of ["week.config.ts", "outline.md", "resources.md"]) {
      const filePath = path.join(folder, fileName);
      if (!fs.existsSync(filePath)) errors.push(`Chýba ${filePath}`);
    }

    for (const dirName of ["examples", "assets", "output"]) {
      const dirPath = path.join(folder, dirName);
      if (!fs.existsSync(dirPath)) errors.push(`Chýba ${dirName}/ pre týždeň ${week.number}`);
    }

    const presentation = presentations.find((candidate) => candidate.weekNumber === week.number);
    if (week.lectureAvailable && !presentation) {
      errors.push(`Týždeň ${week.number} má lectureAvailable=true, ale nemá PPTX prezentáciu v shared/presentations.ts`);
    }

    const exercise = exercises.find((candidate) => candidate.weekNumber === week.number);
    if (week.exerciseAvailable && !exercise) {
      errors.push(`Týždeň ${week.number} má exerciseAvailable=true, ale nemá cvičenie v shared/exercises.ts`);
    }
  }
}

function validatePresentations() {
  const slugs = new Set<string>();

  for (const presentation of presentations) {
    if (slugs.has(presentation.slug)) errors.push(`Duplicitný slug prezentácie: ${presentation.slug}`);
    slugs.add(presentation.slug);

    const week = weeks.find((candidate) => candidate.number === presentation.weekNumber);
    if (!week) {
      errors.push(`Prednáška ${presentation.slug} odkazuje na neexistujúci týždeň ${presentation.weekNumber}`);
      continue;
    }

    if (presentation.slug !== week.slug) {
      errors.push(`Prednáška ${presentation.weekNumber} má slug ${presentation.slug}, ale týždeň má ${week.slug}`);
    }

    for (const [language, source] of Object.entries(presentation.source)) {
      const sourcePath = path.join(process.cwd(), source);
      if (!fs.existsSync(sourcePath)) {
        errors.push(`Chýba ${language} PPTX pre prednášku ${presentation.weekNumber}: ${source}`);
      }
    }
  }
}

function validateExercises() {
  const numbers = new Set<number>();
  const slugs = new Set<string>();
  const staticRoot = path.join(process.cwd(), "web", "static");

  for (const exercise of exercises) {
    if (numbers.has(exercise.number)) errors.push(`Duplicitné číslo cvičenia: ${exercise.number}`);
    numbers.add(exercise.number);

    if (slugs.has(exercise.slug)) errors.push(`Duplicitný slug cvičenia: ${exercise.slug}`);
    slugs.add(exercise.slug);

    if (!/^\d{2}-[a-z0-9-]+$/.test(exercise.slug)) {
      errors.push(`Slug cvičenia ${exercise.number} nemá formát 01-nazov: ${exercise.slug}`);
    }

    const week = weeks.find((candidate) => candidate.number === exercise.weekNumber);
    if (!week) errors.push(`Cvičenie ${exercise.number} odkazuje na neexistujúci týždeň ${exercise.weekNumber}`);

    if (exercise.status === "published") {
      const pagePath = path.join(process.cwd(), "web", "src", "pages", "cvicenia", `${exercise.slug}.astro`);
      if (!fs.existsSync(pagePath)) errors.push(`Publikované cvičenie nemá stránku: ${pagePath}`);
    }

    if (exercise.starterPath && !fs.existsSync(path.join(process.cwd(), exercise.starterPath))) {
      errors.push(`Cvičenie ${exercise.number} nemá starter files: ${exercise.starterPath}`);
    }

    if (exercise.status === "published") {
      const zipPath = path.join(staticRoot, "downloads", `exercise-${String(exercise.number).padStart(2, "0")}-starter.zip`);
      if (!fs.existsSync(zipPath)) errors.push(`Cvičenie ${exercise.number} nemá verejný starter ZIP: ${zipPath}`);
    }

    if (exercise.solutionPath) {
      const solutionPath = path.resolve(process.cwd(), exercise.solutionPath);
      if (!fs.existsSync(solutionPath)) {
        warnings.push(`Cvičenie ${exercise.number} nemá lokálne referenčné riešenia: ${exercise.solutionPath}`);
      } else if (solutionPath.startsWith(path.resolve(staticRoot))) {
        errors.push(`Referenčné riešenia cvičenia ${exercise.number} sú vo verejnom static adresári`);
      }
    }
  }
}

function validatePythonExampleFiles() {
  const python = resolvePython();
  if (!python) {
    warnings.push("Python interpreter nebol nájdený, ukážkové súbory sa neoverili");
    return;
  }

  for (const rootName of ["weeks", "exercises", "solutions"]) {
    for (const filePath of findFiles(path.join(process.cwd(), rootName), ".py")) {
      const result = checkPythonSyntax(python, filePath);

      if (result.error) {
        errors.push(`${filePath}: py_compile sa nedá spustiť (${result.error.message})`);
      } else if (result.status !== 0) {
        errors.push(`${filePath}: py_compile zlyhal\n${result.stderr || result.stdout}`);
      }
    }
  }

  validatePlaygroundFiles(python);
}

// Code of the in-browser editors (exercises/*/playground/) is shown to students as runnable,
// so starters and sample solutions must not only parse but also run without an exception.
// Like the editor, every file runs in a fresh working directory with the test files
// listed in playground/workspace.json.
function validatePlaygroundFiles(python: PythonCommand) {
  const exercisesRoot = path.join(process.cwd(), "exercises");
  if (!fs.existsSync(exercisesRoot)) return;
  const missingPackages = new Set<string>();

  for (const entry of fs.readdirSync(exercisesRoot, { withFileTypes: true })) {
    if (!entry.isDirectory()) continue;

    const exerciseDir = path.join(exercisesRoot, entry.name);
    const playgroundDir = path.join(exerciseDir, "playground");
    const workspacePaths = readWorkspaceConfig(playgroundDir);

    for (const filePath of findFiles(playgroundDir, ".py")) {
      const workDir = fs.mkdtempSync(path.join(os.tmpdir(), "playground-"));
      try {
        for (const relativePath of workspacePaths) {
          const source = path.join(exerciseDir, relativePath);
          if (!fs.existsSync(source)) {
            errors.push(`${playgroundDir}: workspace.json odkazuje na neexistujúcu cestu ${relativePath}`);
            continue;
          }
          fs.cpSync(source, path.join(workDir, relativePath), { recursive: true });
        }

        // Like in the editor, the program runs as main.py next to the test files,
        // so Path(__file__).parent points to them.
        const programPath = path.join(workDir, "main.py");
        fs.copyFileSync(filePath, programPath);

        // -I isolates the run from the project; -X utf8 keeps Unicode output working on Windows consoles.
        // The editor's simplified tkinter is imported instead of the real one, so GUI exercises
        // end at mainloop() like in the browser instead of opening a window.
        const result = spawnSync(python.command, [...python.args, "-I", "-X", "utf8", "-c", PLAYGROUND_RUNNER, TKINTER_SHIM_DIR, programPath], {
          cwd: workDir,
          encoding: "utf8",
          timeout: 10000
        });

        if (result.error) {
          errors.push(`${filePath}: spustenie zlyhalo (${result.error.message})`);
        } else if (result.status === MISSING_PACKAGE_EXIT_CODE) {
          missingPackages.add(result.stdout.trim());
        } else if (result.status !== 0) {
          errors.push(`${filePath}: kód editora skončil chybou\n${result.stderr || result.stdout}`);
        }
      } finally {
        fs.rmSync(workDir, { recursive: true, force: true });
      }
    }
  }

  for (const name of missingPackages) {
    warnings.push(`balík ${name} nie je v lokálnom Pythone nainštalovaný, kód editora, ktorý ho importuje, sa overil iba syntakticky`);
  }
}

function readWorkspaceConfig(playgroundDir: string): string[] {
  const configPath = path.join(playgroundDir, "workspace.json");
  if (!fs.existsSync(configPath)) return [];

  try {
    const config = JSON.parse(fs.readFileSync(configPath, "utf8")) as { copy?: unknown };
    if (Array.isArray(config.copy) && config.copy.every((item) => typeof item === "string")) return config.copy;
    errors.push(`${configPath}: "copy" musí byť zoznam relatívnych ciest`);
  } catch (error) {
    errors.push(`${configPath}: neplatný JSON (${error instanceof Error ? error.message : String(error)})`);
  }
  return [];
}

function resolvePython(): PythonCommand | undefined {
  const candidates: PythonCommand[] = [
    { command: "python", args: [] },
    { command: "py", args: ["-3"] }
  ];

  for (const candidate of candidates) {
    const result = spawnSync(candidate.command, [...candidate.args, "--version"], {
      encoding: "utf8",
      timeout: 3000
    });

    if (!result.error && result.status === 0) return candidate;
  }

  return undefined;
}

function checkPythonSyntax(python: PythonCommand, filePath: string) {
  const syntaxCheck = [
    "import ast",
    "import pathlib",
    "import sys",
    "path = pathlib.Path(sys.argv[1])",
    "ast.parse(path.read_text(encoding='utf-8'), filename=str(path))"
  ].join("\n");

  return spawnSync(python.command, [...python.args, "-c", syntaxCheck, filePath], {
    cwd: process.cwd(),
    encoding: "utf8",
    timeout: 5000
  });
}

function findFiles(root: string, extension: string): string[] {
  if (!fs.existsSync(root)) return [];

  const found: string[] = [];
  for (const entry of fs.readdirSync(root, { withFileTypes: true })) {
    const fullPath = path.join(root, entry.name);
    if (entry.isDirectory()) found.push(...findFiles(fullPath, extension));
    if (entry.isFile() && entry.name.endsWith(extension)) found.push(fullPath);
  }
  return found;
}
