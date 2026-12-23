"""Recreate data/ from the two workbooks embedded in the assignment .docx.

Usage: python prepare_inputs.py <assignment.docx>
Values are exported unchanged; dates are written as YYYY-MM-DD.
"""
import csv, io, sys, zipfile
from pathlib import Path
import openpyxl

OUT = Path(__file__).parent / "data"
OUT.mkdir(exist_ok=True)
with zipfile.ZipFile(sys.argv[1]) as z:
    emb = {Path(n).suffix: z.read(n) for n in z.namelist() if "/embeddings/" in n}
(OUT / "TransformationSpec.xlsx").write_bytes(emb[".xlsx"])
ws = openpyxl.load_workbook(io.BytesIO(emb[".xlsm"]), data_only=True)["CustomerExtract"]
fmt = lambda v: "" if v is None else v.strftime("%Y-%m-%d") if hasattr(v, "strftime") else v
with open(OUT / "CustomerExtract.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows([[fmt(v) for v in r] for r in ws.iter_rows(values_only=True)])
print("rows:", ws.max_row - 1, "columns:", ws.max_column)
