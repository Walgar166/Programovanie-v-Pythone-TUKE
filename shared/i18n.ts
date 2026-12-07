export const languages = [
  { code: "sk", label: "SK", name: "Slovenčina" },
  { code: "en", label: "EN", name: "English" }
] as const;

export type Language = (typeof languages)[number]["code"];
export type LocalizedString = Record<Language, string>;
export type I18nDictionary = Record<string, LocalizedString>;
export type I18nValues = Record<string, string | number>;

export const defaultLanguage: Language = "sk";
export const languageStorageKey = "python-course.language";

export const localizedCourse = {
  title: {
    sk: "Programovanie v Pythone",
    en: "Programming in Python"
  },
  description: {
    sk: "Python ako praktický jazyk pre automatizáciu, aplikácie, dáta, webové služby, testovanie a ďalšie oblasti softvérového vývoja.",
    en: "Python as a practical language for automation, applications, data work, web services, testing and other areas of software development."
  },
  university: {
    sk: "Technická univerzita v Košiciach",
    en: "Technical University of Košice"
  },
  faculty: {
    sk: "Fakulta elektrotechniky a informatiky",
    en: "Faculty of Electrical Engineering and Informatics"
  }
} satisfies Record<string, LocalizedString>;

export const uiTranslations = {
  "course.title": localizedCourse.title,
  "course.description": localizedCourse.description,
  "course.university": localizedCourse.university,
  "course.faculty": localizedCourse.faculty,

  "nav.home": { sk: "Úvod", en: "Home" },
  "nav.lectures": { sk: "Prednášky", en: "Lectures" },
  "nav.exercises": { sk: "Cvičenia", en: "Exercises" },
  "nav.project": { sk: "Projekt", en: "Project" },
  "nav.guides": { sk: "Návody", en: "Guides" },
  "nav.cheatsheet": { sk: "Cheatsheet", en: "Cheatsheet" },
  "nav.aria": { sk: "Hlavná navigácia", en: "Main navigation" },

  "language.label": { sk: "Jazyk", en: "Language" },
  "language.sk": { sk: "Slovenčina", en: "Slovak" },
  "language.en": { sk: "Angličtina", en: "English" },

  "footer.separator": { sk: "·", en: "·" },

  "ui.copy": { sk: "Kopírovať", en: "Copy" },
  "ui.copied": { sk: "Skopírované", en: "Copied" },
  "ui.backHome": { sk: "← Späť na úvod", en: "← Back to home" },
  "ui.backLectures": { sk: "← Späť na prednášky", en: "← Back to lectures" },
  "ui.continueProject": { sk: "Pokračovať na stránku Projekt", en: "Continue to Project" },
  "ui.continueCheatsheet": { sk: "Pokračovať na Cheatsheet", en: "Continue to Cheatsheet" },
  "ui.unavailable": { sk: "zatiaľ nedostupné", en: "not available yet" },

  "notFound.title": { sk: "Stránka sa nenašla.", en: "Page not found." },
  "notFound.description": {
    sk: "Požadovaná adresa neexistuje alebo bola presunutá.",
    en: "The requested address does not exist or has been moved."
  },

  "lecture.back": { sk: "← Prednášky", en: "← Lectures" },
  "lecture.fullscreen": { sk: "Celá obrazovka", en: "Fullscreen" },
  "lecture.neighbors": { sk: "Susedné prednášky", en: "Adjacent lectures" },
  "lecture.previousLabel": { sk: "← Prednáška {number}", en: "← Lecture {number}" },
  "lecture.nextLabel": { sk: "Prednáška {number} →", en: "Lecture {number} →" },
  "lecture.lockedTitle": { sk: "Materiál zatiaľ nie je zverejnený.", en: "This material is not published yet." },

  "exercise.done": { sk: "Hotovo", en: "Done" },
  "exercise.back": { sk: "← Cvičenia", en: "← Exercises" },
  "exercise.markDone": { sk: "Označiť ako hotové: {title}", en: "Mark as done: {title}" },
  "exercise.completedProgress": { sk: "{done} / {total} hotových", en: "{done} of {total} tasks completed" },
  "exercise.markAll": { sk: "Označiť všetko ako hotové", en: "Mark all as done" },
  "exercise.resetProgress": { sk: "Resetovať označenie", en: "Reset progress" },
  "exercise.resetTitle": { sk: "Resetovať označenie?", en: "Reset progress?" },
  "exercise.resetBody": {
    sk: "V tomto cvičení sa zruší označenie všetkých úloh ako hotových.",
    en: "This will clear all completed task marks in this exercise."
  },
  "exercise.cancel": { sk: "Zrušiť", en: "Cancel" },
  "exercise.resetConfirm": { sk: "Resetovať", en: "Reset" },
  "exercise.neighbors": { sk: "Susedné cvičenia", en: "Adjacent exercises" },
  "exercise.previousLabel": { sk: "← Cvičenie {number}", en: "← Exercise {number}" },
  "exercise.nextLabel": { sk: "Cvičenie {number} →", en: "Exercise {number} →" },
  "exercise.codeSample": { sk: "ukážka kódu", en: "code sample" },
  "exercise.expectedOutput": { sk: "očakávaný výstup", en: "expected output" },

  "playground.run": { sk: "Spustiť", en: "Run" },
  "playground.stop": { sk: "Zastaviť", en: "Stop" },
  "playground.reset": { sk: "Obnoviť pôvodný kód", en: "Restore original code" },
  "playground.resetConfirm": {
    sk: "Obnoviť pôvodný kód? Vaše úpravy v tomto editore sa stratia.",
    en: "Restore the original code? Your changes in this editor will be lost."
  },
  "playground.showSolution": { sk: "Zobraziť riešenie", en: "Show solution" },
  "playground.hideSolution": { sk: "Skryť riešenie", en: "Hide solution" },
  "playground.shortcut":{ sk: "Ctrl + Enter spustí kód", en: "Ctrl + Enter runs the code" },
  "playground.loading": {
    sk: "Načítava sa Python… Prvé spustenie môže trvať niekoľko sekúnd.",
    en: "Loading Python… The first run may take a few seconds."
  },
  "playground.running": { sk: "Program beží…", en: "Running…" },
  "playground.finished": { sk: "Program skončil", en: "Program finished" },
  "playground.failed": { sk: "Program skončil chybou", en: "Program ended with an error" },
  "playground.stopped": { sk: "Zastavené", en: "Stopped" },
  "playground.stoppedNote": {
    sk: "Program bol zastavený. Ďalšie spustenie znova načíta interpreter.",
    en: "The program was stopped. The next run reloads the interpreter."
  },
  "playground.noOutput": { sk: "Program nič nevypísal.", en: "The program printed nothing." },
  "playground.truncated": {
    sk: "Výstup je príliš dlhý, zvyšok sa nezobrazuje.",
    en: "The output is too long; the rest is not shown."
  },
  "playground.loadError": {
    sk: "Python sa nepodarilo načítať. Skontrolujte pripojenie na internet a skúste to znova.",
    en: "Python could not be loaded. Check your internet connection and try again."
  },
  "playground.guiOpen": { sk: "Okno aplikácie je otvorené", en: "The application window is open" },
  "playground.guiClosed": { sk: "Okno aplikácie bolo zatvorené", en: "The application window was closed" },
  "playground.closeWindow": { sk: "Zavrieť okno", en: "Close window" },
  "playground.tkUnsupported": {
    sk: "{name} online editor nepodporuje. Program spustite lokálne príkazom python.",
    en: "{name} is not supported in the online editor. Run the program locally with python."
  },
  "playground.breakpoint": {
    sk: "breakpoint() na riadku {line} vo funkcii {function}: online editor program nezastaví, vypíše lokálne premenné:",
    en: "breakpoint() at line {line} in {function}: the online editor does not pause the program; local variables:"
  },
  "playground.packageError": {
    sk: "Balík importovaný v kóde sa nepodarilo stiahnuť. Skontrolujte pripojenie na internet a skúste to znova.",
    en: "A package imported by the code could not be downloaded. Check your internet connection and try again."
  },
  "playground.inputUnsupported": {
    sk: "input() v editore na stránke nie je podporovaný. Vstupné dáta zapíšte priamo do kódu.",
    en: "input() is not supported in the in-page editor. Put the input data directly in the code."
  }
} satisfies I18nDictionary;

export const weekTitleTranslations = {
  1: { sk: "Úvod ku Pythonu", en: "Introduction to Python" },
  2: { sk: "Skriptovanie a automatizácia", en: "Scripting and Automation" },
  3: { sk: "GUI a event-driven programovanie", en: "GUI and Event-Driven Programming" },
  4: { sk: "Testovanie, debugging a kvalita kódu", en: "Testing, Debugging and Code Quality" },
  5: { sk: "Internet, HTTP a API", en: "Internet, HTTP and APIs" },
  6: { sk: "Databázy v Pythone", en: "Databases in Python" },
  7: { sk: "Data Science v Pythone", en: "Data Science in Python" },
  8: { sk: "Web scraping a automatizácia prehliadača", en: "Web Scraping and Browser Automation" },
  9: { sk: "Bezpečné programovanie v Pythone", en: "Secure Programming in Python" },
  10: { sk: "Web backend v Pythone", en: "Web Backends in Python" }
} satisfies Record<number, LocalizedString>;

export const learningAreaTranslations = [
  { sk: "moderný Python", en: "modern Python" },
  { sk: "skriptovanie a automatizácia", en: "scripting and automation" },
  { sk: "GUI", en: "GUI" },
  { sk: "testovanie", en: "testing" },
  { sk: "HTTP a API", en: "HTTP and APIs" },
  { sk: "databázy", en: "databases" },
  { sk: "Data Science", en: "Data Science" },
  { sk: "web scraping", en: "web scraping" },
  { sk: "bezpečnosť", en: "security" },
  { sk: "web backend", en: "web backends" }
] satisfies LocalizedString[];

export const academicResourceTranslations = {
  "CS50's Introduction to Programming with Python": {
    sk: "Samostatný úvod do Pythonu s úlohami a praktickými príkladmi.",
    en: "A self-contained introduction to Python with assignments and practical examples."
  },
  "Introduction to Computer Science and Programming in Python": {
    sk: "MIT OpenCourseWare kurz k základom programovania a výpočtového myslenia v Pythone.",
    en: "An MIT OpenCourseWare course on programming fundamentals and computational thinking with Python."
  },
  "CS106A — Programming Methodology": {
    sk: "Kurz zameraný na metodiku programovania a riešenie problémov.",
    en: "A course focused on programming methodology and problem solving."
  },
  "15-112 — Fundamentals of Programming and Computer Science": {
    sk: "Rozsiahly kurz základov programovania a informatiky s dôrazom na prax.",
    en: "A broad programming and computer science fundamentals course with a strong practical focus."
  },
  "Python Programming MOOC": {
    sk: "Otvorený online kurz Pythonu s postupnými programátorskými úlohami.",
    en: "An open online Python course with incremental programming exercises."
  }
} satisfies Record<string, LocalizedString>;

export function isLanguage(value: string | null | undefined): value is Language {
  return value === "sk" || value === "en";
}

export function interpolate(value: string, values: I18nValues = {}) {
  return value.replace(/\{(\w+)\}/g, (match, key) => String(values[key] ?? match));
}

export function translate(dictionary: I18nDictionary, key: string, language: Language, values?: I18nValues) {
  const entry = dictionary[key];
  const value = entry?.[language] ?? entry?.[defaultLanguage] ?? key;
  return interpolate(value, values);
}

export function formatLocalizedDate(lectureAt: string | null | undefined, language: Language, timezone = "Europe/Bratislava") {
  if (!lectureAt) return "";

  return new Intl.DateTimeFormat(language === "en" ? "en-GB" : "sk-SK", {
    timeZone: timezone,
    day: "numeric",
    month: language === "en" ? "short" : "numeric",
    year: "numeric",
    hour: "2-digit",
    minute: "2-digit",
    hourCycle: "h23"
  })
    .format(new Date(lectureAt))
    .replace(", ", " · ");
}

export function formatLocalizedDay(lectureAt: string | null | undefined, language: Language, timezone = "Europe/Bratislava") {
  if (!lectureAt) return "";

  return new Intl.DateTimeFormat(language === "en" ? "en-GB" : "sk-SK", {
    timeZone: timezone,
    day: "numeric",
    month: language === "en" ? "short" : "numeric",
    year: "numeric"
  }).format(new Date(lectureAt));
}

export function formatLocalizedTime(lectureAt: string | null | undefined, language: Language, timezone = "Europe/Bratislava") {
  if (!lectureAt) return "";

  return new Intl.DateTimeFormat(language === "en" ? "en-GB" : "sk-SK", {
    timeZone: timezone,
    hour: "2-digit",
    minute: "2-digit",
    hourCycle: "h23"
  }).format(new Date(lectureAt));
}
