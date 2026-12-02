"""Compile every notes/<course>/main.tex into notes/pdf/<course>.pdf.

Quarto runs this automatically before each render (see `pre-render` in
_quarto.yml), so `quarto preview` and `quarto publish gh-pages` always ship
up-to-date PDFs. You can also run it on its own:  python scripts/build_notes.py

Folders whose names start with "_" (like notes/_template) are skipped.
A note that fails to compile is reported but does not stop the site build;
the previous PDF, if any, is kept.
"""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTES = ROOT / "notes"
OUT = NOTES / "pdf"


def main() -> int:
    if shutil.which("latexmk") is None:
        print("[notes] latexmk not found: skipping PDF build. "
              "Install a TeX distribution (MacTeX, TeX Live or MiKTeX).")
        return 0

    OUT.mkdir(exist_ok=True)
    courses = sorted(
        d for d in NOTES.iterdir()
        if d.is_dir() and not d.name.startswith(("_", ".")) and d.name != "pdf"
        and (d / "main.tex").exists()
    )
    failed = []
    for course in courses:
        result = subprocess.run(
            ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error",
             "-outdir=build", "main.tex"],
            cwd=course, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
        )
        pdf = course / "build" / "main.pdf"
        if result.returncode == 0 and pdf.exists():
            shutil.copy2(pdf, OUT / f"{course.name}.pdf")
            print(f"[notes] {course.name}: ok")
        else:
            failed.append(course.name)
            errors = [l for l in result.stdout.splitlines() if l.startswith("!")]
            print(f"[notes] {course.name}: FAILED. First error: "
                  f"{errors[0] if errors else 'see notes/' + course.name + '/build/main.log'}")

    if failed:
        print(f"[notes] {len(failed)} note(s) failed to compile: {', '.join(failed)}. "
              "The site will still build with the last good PDFs.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
