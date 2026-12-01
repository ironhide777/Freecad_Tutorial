# Beginner Workbook (Part 1) — source

- `workbook.md` is the source text. `Workbook.odt` and `Workbook.pdf` in the repo root are built from it.
- `images/` holds the pictures. FreeCAD screenshots are real captures from FreeCAD 1.1.4, made by the scripts in `tools/` (run inside FreeCAD's GUI).
- Rebuild:
  ```
  pandoc workbook.md -o ../Workbook.odt --reference-doc=<old Workbook.odt> -s
  soffice --headless --convert-to pdf ../Workbook.odt --outdir ..
  ```
- Editing in LibreOffice is still welcome; mention it in your pull request so the source can be updated too.

Progress: Chapter 1 complete. Chapters 2–8 are outlines, being filled in one at a time.
