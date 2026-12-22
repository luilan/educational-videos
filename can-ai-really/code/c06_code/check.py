"""Put every formula in a real spreadsheet program (LibreOffice) on both sheets and compare the results.

See README.md for the docker command.
"""
import json
import re
import subprocess
import sys
from datetime import date, datetime

from openpyxl import Workbook, load_workbook
from openpyxl.worksheet.formula import ArrayFormula

from tasks import TASKS, Not

NEW = ("XLOOKUP XMATCH LET LAMBDA TEXTSPLIT TEXTBEFORE TEXTAFTER TEXTJOIN CONCAT IFS SWITCH MAXIFS MINIFS IFNA TAKE DROP SEQUENCE VSTACK HSTACK "
       "TOCOL TOROW CHOOSECOLS CHOOSEROWS SCAN REDUCE MAP BYROW BYCOL MAKEARRAY DAYS UNICHAR NUMBERVALUE").split()


def xl(f):
    """As the file format wants it: commas between arguments (LibreOffice also accepts semicolons when you type), prefixes on newer functions."""
    parts = re.split(r'("[^"]*"|\{[^}]*\})', f)
    f = "".join(p if i % 2 else p.replace(";", ",") for i, p in enumerate(parts))
    f = re.sub(r"\b(" + "|".join(NEW) + r")\(", r"_xlfn.\1(", f)
    f = re.sub(r"\b(FILTER|SORT)\(", r"_xlfn._xlws.\1(", f)
    return re.sub(r"\b(UNIQUE|SORTBY)\(", r"_xlfn.\1(", f)


def ok(v, want):
    if isinstance(want, Not):
        return not isinstance(v, (int, float)) if want.what == "number" else v != want.what and not str(v).startswith(("#", "Err"))
    if isinstance(want, date):
        n = (want - date(1899, 12, 30)).days
        return (v.date() == want) if isinstance(v, datetime) else v == n
    if isinstance(want, str):
        return v == want
    return isinstance(v, (int, float)) and abs(v - want) < 1e-6


out = {}
for name in sys.argv[1:]:
    data = json.load(open(name))
    by = {t[0]: t for t in TASKS}
    wb = Workbook()
    wb.remove(wb.active)
    for i, r in enumerate(data["replies"]):
        m = re.findall(r"FINAL:\s*`?\s*(=.*?)`?\s*$", r["reply"].replace("**", ""), re.M)
        r["formula"] = m[-1] if m else None
        for k, (cells, _) in enumerate(by[r["task"]][2:4]):
            ws = wb.create_sheet(f"s{i}_{k}")
            for c, v in cells.items():
                ws[c] = v
            if r["formula"]:
                ws["H40"] = xl(r["formula"])  # typed and entered normally
                ws["H42"] = ArrayFormula("H42", xl(r["formula"]))  # entered with Ctrl+Shift+Enter
    wb.save("/tmp/in.xlsx")
    subprocess.run("cd /tmp && rm -rf o && soffice -env:UserInstallation=file:///tmp/lo --headless --convert-to xlsx --outdir o in.xlsx", shell=True, check=True, capture_output=True)
    res = load_workbook("/tmp/o/in.xlsx", data_only=True)
    for i, r in enumerate(data["replies"]):
        for k, key in enumerate(("tidy", "awkward")):
            vs = [res[f"s{i}_{k}"][c].value for c in ("H40", "H42")]
            v = next((v for v in vs if ok(v, by[r["task"]][2 + k][1])), vs[0])  # right if either way of entering it is right
            r[key + "_got"] = v.isoformat() if hasattr(v, "isoformat") else v
            r[key] = bool(r["formula"]) and ok(v, by[r["task"]][2 + k][1])
    json.dump(data, open(name, "w"), indent=1, ensure_ascii=False, default=str)
    rows = data["replies"]
    out[name[:-5]] = {"of": len(rows), "tidy": sum(r["tidy"] for r in rows), "awkward": sum(r["awkward"] for r in rows)}
    print(name, out[name[:-5]])
    for r in rows:
        if not (r["tidy"] and r["awkward"]):
            print("  ", r["task"], "| tidy", r["tidy"], r["tidy_got"], "| awkward", r["awkward"], r["awkward_got"], "|", r["formula"])
json.dump(out, open("scores.json", "w"), indent=1)
