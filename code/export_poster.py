"""Export existing native poster and compile the matching print PDF.

Run build_poster.py first. Requires LibreOffice, Tectonic, pdftoppm and the
Times New Roman / Arial fonts. Every raster is embedded losslessly.
"""
from pathlib import Path
import json
import shutil
import subprocess
import tempfile
import fitz

ROOT = Path(__file__).resolve().parents[1]
for name in ["build", "delivery"]:
    (ROOT / name).mkdir(exist_ok=True)
for program in ["soffice", "tectonic", "pdftoppm"]:
    if shutil.which(program) is None:
        raise SystemExit(f"Required program not found: {program}")
pdf_filter = "pdf:impress_pdf_Export:" + json.dumps({
    "UseLosslessCompression": {"type": "boolean", "value": "true"},
    "ReduceImageResolution": {"type": "boolean", "value": "false"},
}, separators=(",", ":"))
with tempfile.TemporaryDirectory(prefix="sleep-poster-export-") as profile:
    subprocess.run([
        "soffice", "-env:UserInstallation=" + Path(profile).as_uri(),
        "--headless", "--convert-to", pdf_filter,
        "--outdir", str(ROOT / "build"),
        str(ROOT / "build/Template_Decorations.pptx"),
        str(ROOT / "exports/Sleep_Poster_Editable.pptx"),
    ], check=True)
shutil.copy2(ROOT / "build/Template_Decorations.pdf",
             ROOT / "assets/template_decorations_lossless.pdf")
subprocess.run(["tectonic", "poster.tex"], cwd=ROOT / "latex", check=True)
shutil.copy2(ROOT / "latex/poster.pdf", ROOT / "delivery/Sleep_Poster_Print.pdf")
subprocess.run([
    "pdftoppm", "-f", "1", "-singlefile", "-scale-to", "1890", "-png",
    str(ROOT / "delivery/Sleep_Poster_Print.pdf"),
    str(ROOT / "delivery/Sleep_Poster_Preview"),
], check=True)
with fitz.open(ROOT / "delivery/Sleep_Poster_Print.pdf") as document:
    page = document[0]
    for name, bounds, width in [
        ("Methods_Detail", (350, 196, 900, 425), 2300),
        ("Motivation_Methods_Detail", (30, 151, 900, 425), 2600),
        ("Results_Detail", (60, 444, 852, 818), 2600),
        ("Footer_Detail", (30, 1139, 875, 1180), 2200),
        ("Discussion_Insight_Detail", (30, 880, 875, 1120), 2400),
        ("Insight_Detail", (630, 802, 895, 1120), 1400),
    ]:
        clip = fitz.Rect(*(value * 72 / 25.4 for value in bounds))
        scale = width / clip.width
        page.get_pixmap(matrix=fitz.Matrix(scale, scale), clip=clip,
                        alpha=False).save(ROOT / "delivery" / (name + ".png"))
print(ROOT / "exports/Sleep_Poster_Editable.pptx")
print(ROOT / "delivery/Sleep_Poster_Print.pdf")
print(ROOT / "delivery/Sleep_Poster_Preview.png")
