"""Generate FICTIONAL sample datasets for the AI-in-RMG training repo.
Stdlib only. Usage: python3 gen_data.py <output_dir>
"""
import csv, os, random, sys, zipfile
from xml.sax.saxutils import escape

random.seed(2026)
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
SHEETS = {}  # name -> rows (incl. header) for the combined workbook


def write(name, header, rows, sheet=None):
    with open(os.path.join(OUT, name), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    if sheet:
        SHEETS[sheet] = [header] + rows


# ---------------------------------------------------------------- production
STYLES = [  # line, buyer, style, item, smv, operators, helpers, target_eff
    ("Line-01", "Buyer A (EU)", "ST-1101", "Basic T-shirt", 6.2, 30, 8, 0.65),
    ("Line-02", "Buyer A (EU)", "ST-1101", "Basic T-shirt", 6.2, 30, 8, 0.65),
    ("Line-03", "Buyer B (US)", "ST-2204", "Polo shirt", 11.8, 36, 9, 0.60),
    ("Line-04", "Buyer B (US)", "ST-2204", "Polo shirt", 11.8, 36, 9, 0.60),
    ("Line-05", "Buyer C (UK)", "ST-3307", "Ladies top", 9.5, 32, 8, 0.60),
    ("Line-06", "Buyer C (UK)", "ST-3307", "Ladies top", 9.5, 32, 8, 0.60),
    ("Line-07", "Buyer D (EU)", "ST-4410", "Kids trouser", 14.5, 38, 10, 0.58),
    ("Line-08", "Buyer D (EU)", "ST-4410", "Kids trouser", 14.5, 38, 10, 0.58),
    ("Line-09", "Buyer E (CA)", "ST-5512", "Hoodie", 19.0, 42, 10, 0.55),
    ("Line-10", "Buyer E (CA)", "ST-5512", "Hoodie", 19.0, 42, 10, 0.55),
]
DATES = ["2026-11-01", "2026-11-02", "2026-11-03", "2026-11-04", "2026-11-05"]
# planned problems so the AI has something real to find
EVENTS = {
    ("Line-07", "2026-11-03"): (0.62, 95, "Overlock machine breakdown, 2 machines down 95 min"),
    ("Line-07", "2026-11-04"): (0.78, 40, "Machine repaired late morning; operators re-balanced"),
    ("Line-04", "2026-11-02"): (0.80, 20, "Collar shortage from cutting until 11 am"),
    ("Line-09", "2026-11-01"): (0.70, 30, "New style changeover (learning curve)"),
    ("Line-09", "2026-11-02"): (0.82, 0, "Changeover day 2"),
    ("Line-06", "2026-11-05"): (0.74, 0, "4 operators absent"),
}
prod_rows = []
for d in DATES:
    for line, buyer, style, item, smv, ops, hlp, teff in STYLES:
        hours = 10
        manpower = ops + hlp
        target = int(manpower * hours * 60 * teff / smv)
        factor, downtime, remark = EVENTS.get((line, d), (random.uniform(0.88, 1.06), 0, ""))
        if line == "Line-02":  # chronic slight under-performance
            factor = min(factor, random.uniform(0.82, 0.88))
            remark = remark or "Operators slow on sleeve attach"
        actual = int(target * factor)
        rejects = int(actual * random.uniform(0.012, 0.035))
        if line == "Line-05":
            rejects = int(actual * random.uniform(0.05, 0.07))
            remark = remark or "High rework on neck binding"
        eff = round(actual * smv / (manpower * hours * 60) * 100, 1)
        prod_rows.append([d, "Floor-" + ("1" if int(line[-2:]) <= 5 else "2"), line, buyer, style, item,
                          smv, ops, hlp, hours, target, actual, rejects, downtime, eff, remark])
write("daily-production-data.csv",
      ["Date", "Floor", "Line", "Buyer", "Style", "Item", "SMV", "Operators", "Helpers", "Working Hours",
       "Target (pcs)", "Actual Output (pcs)", "Rejects (pcs)", "Downtime (min)", "Efficiency %", "Remarks"],
      prod_rows, "Production")

# ------------------------------------------------------------- messy version
messy = []
line_alias = lambda l: random.choice([l, l.replace("Line-0", "L").replace("Line-", "L"), l.lower().replace("-", " "), l + " "])
date_alias = lambda d: random.choice([d, "{2}/{1}/{0}".format(*d.split("-")), "{2}-Nov-{0}".format(*d.split("-")), "{2}.{1}.{0}".format(*d.split("-"))])
for r in prod_rows[:30]:
    actual = r[11]
    actual_s = random.choice([str(actual), f"{actual:,}", f"{actual} pcs", str(actual)])
    if random.random() < 0.07:
        actual_s = ""
    messy.append([date_alias(r[0]), line_alias(r[2]), r[4], r[10], actual_s, r[12]])
messy.append(messy[4][:])  # a duplicate row
write("messy-production-data.csv", ["date", "line no", "style", "target", "output", "reject"], messy)

# ---------------------------------------------------------------- QC defects
DEFECTS = [  # type, category, operation, weight per line-group
    ("Broken stitch", "Sewing", "Side seam"), ("Skip stitch", "Sewing", "Hemming"),
    ("Open seam", "Sewing", "Shoulder join"), ("Uneven hem", "Sewing", "Bottom hem"),
    ("Puckering", "Sewing", "Neck binding"), ("Raw edge", "Sewing", "Sleeve attach"),
    ("Oil spot", "Cleanliness", "-"), ("Dirty mark", "Cleanliness", "-"),
    ("Measurement out of tolerance", "Measurement", "-"), ("Shade variation", "Fabric", "-"),
    ("Fabric hole", "Fabric", "-"), ("Label misplaced", "Trims/Labels", "Label attach"),
    ("Wrong care label", "Trims/Labels", "Label attach"), ("Uncut thread", "Finishing", "Thread trimming"),
]
qc_rows = []
for d in DATES:
    for line, buyer, style, item, *_ in STYLES:
        checked = random.choice([400, 500, 600])
        n_types = random.randint(2, 5)
        picks = random.sample(DEFECTS, n_types)
        if line == "Line-05":
            picks = [DEFECTS[4]] + picks  # recurring puckering at neck binding
        if line == "Line-03":
            picks = [DEFECTS[7]] + picks  # dirty mark recurring
        seen = set()
        for t, cat, op in picks:
            if t in seen:
                continue
            seen.add(t)
            cnt = random.randint(1, 6)
            if line == "Line-05" and t == "Puckering":
                cnt = random.randint(14, 22)
            if line == "Line-03" and t == "Dirty mark":
                cnt = random.randint(7, 11)
            qc_rows.append([d, line, buyer, style, item, checked, t, cat, op, cnt,
                            random.choice(["QI-07", "QI-12", "QI-15", "QI-21"])])
write("qc-defect-log.csv",
      ["Date", "Line", "Buyer", "Style", "Item", "Checked Qty (pcs)", "Defect Type", "Defect Category",
       "Operation", "Defect Count", "Inspector ID"], qc_rows, "QC Defects")

# ------------------------------------------------------- IE operation bulletin
OPS = [  # op, machine, smv, operators
    ("Shoulder join", "Overlock 4T", 0.42, 2), ("Neck rib tack", "Single needle", 0.25, 1),
    ("Neck rib attach", "Overlock 4T", 0.55, 2), ("Neck top stitch", "Flatlock", 0.48, 2),
    ("Back tape", "Single needle", 0.60, 1), ("Label attach", "Single needle", 0.35, 1),
    ("Sleeve hem", "Flatlock", 0.52, 2), ("Sleeve attach", "Overlock 4T", 0.85, 2),
    ("Side seam", "Overlock 4T", 0.95, 3), ("Side seam tack", "Single needle", 0.30, 1),
    ("Bottom hem", "Flatlock", 0.62, 2), ("Thread trimming", "Manual", 0.45, 2),
    ("Inline inspection", "Manual", 0.40, 1),
]
ie_rows = []
for i, (op, mc, smv, n) in enumerate(OPS, 1):
    cap = round(60 / smv * n, 0)
    # observed outputs: some operators below standard
    obs = round(cap * random.uniform(0.80, 0.98), 0)
    if op == "Back tape":
        obs = round(cap * 0.82, 0)
    ie_rows.append(["ST-1105 crew-neck T-shirt", f"OP-{i:02d}", op, mc, smv, n, int(cap), int(obs)])
write("ie-operation-bulletin-tshirt.csv",
      ["Style", "Op No", "Operation", "Machine Type", "SMV (min)", "Operators Allocated",
       "Capacity per Hour at 100% (pcs)", "Observed Output per Hour (pcs)"], ie_rows, "IE Bulletin")

opr_rows = []
for i in range(1, 21):
    op = OPS[(i - 1) % len(OPS)]
    smv = op[2]
    produced = int(random.uniform(0.55, 1.05) * 60 / smv * 8)
    if i in (7, 15):
        produced = int(0.45 * 60 / smv * 8)
    eff = round(produced * smv / (8 * 60) * 100, 1)
    opr_rows.append([f"EMP-{1000 + i}", "Line-01", op[0], op[1], smv, 8, produced, eff,
                     random.choice(["A", "B", "B", "C"]), random.choice([3, 6, 12, 18, 24, 36])])
write("operator-performance.csv",
      ["Operator ID", "Line", "Operation", "Machine Type", "SMV (min)", "Hours Worked", "Pieces Produced", "Efficiency %",
       "Skill Grade", "Experience (months)"], opr_rows, "Operators")

# ------------------------------------------------------------------ inventory
INV = [
    ("FAB-001", "Single jersey 160 GSM, Navy", "Fabric", "kg", 4200, 1800, 3900, 3600, 2000, "Supplier F1", 21),
    ("FAB-002", "Single jersey 160 GSM, White", "Fabric", "kg", 3100, 0, 2650, 3200, 1500, "Supplier F1", 21),
    ("FAB-003", "Pique 220 GSM, Black", "Fabric", "kg", 5200, 2500, 4100, 3000, 2500, "Supplier F2", 28),
    ("FAB-004", "Twill 240 GSM, Khaki", "Fabric", "m", 9800, 0, 6200, 7000, 3000, "Supplier F3", 35),
    ("FAB-005", "Fleece 300 GSM, Grey melange", "Fabric", "kg", 2600, 3000, 2900, 6100, 2000, "Supplier F4", 30),
    ("TRM-101", "Main label (woven)", "Trims", "pcs", 48000, 0, 31000, 22000, 15000, "Supplier T1", 14),
    ("TRM-102", "Care label", "Trims", "pcs", 52000, 30000, 36000, 40000, 15000, "Supplier T1", 14),
    ("TRM-103", "Polo button 18L", "Trims", "pcs", 60000, 0, 52000, 30000, 20000, "Supplier T2", 18),
    ("TRM-104", "Zipper 7in metal", "Trims", "pcs", 8000, 0, 7100, 9000, 3000, "Supplier T3", 25),
    ("TRM-105", "Drawcord 140cm", "Trims", "pcs", 12000, 6000, 9500, 10000, 4000, "Supplier T4", 15),
    ("TRM-106", "Sewing thread 40/2 (5000m)", "Trims", "cone", 900, 300, 820, 600, 400, "Supplier T5", 10),
    ("PKG-201", "Polybag 30x40cm", "Packing", "pcs", 70000, 0, 45000, 38000, 20000, "Supplier P1", 7),
    ("PKG-202", "Export carton 5-ply", "Packing", "pcs", 2500, 1000, 2900, 1800, 800, "Supplier P2", 7),
]
ON_ORDER = {  # item: (qty on pending PO, expected delivery)
    "FAB-001": (2000, "2026-11-20"), "FAB-002": (0, ""), "FAB-003": (0, ""),
    "FAB-004": (4000, "2026-11-25"), "FAB-005": (1500, "2026-12-10 (delayed from 2026-11-15)"),
    "TRM-101": (10000, "2026-11-18"), "TRM-102": (0, ""), "TRM-103": (25000, "2026-11-22"),
    "TRM-104": (9000, "2026-12-09 (delayed; partial 8,000 + 1,000 on 2026-12-15)"),
    "TRM-105": (3000, "2026-11-19"), "TRM-106": (0, ""), "PKG-201": (20000, "2026-11-12"),
    "PKG-202": (1500, "2026-11-14"),
}
inv_rows = []
for code, desc, cat, unit, opening, rcv, issued, req, reorder, sup, lt in INV:
    closing = opening + rcv - issued
    oo, eta = ON_ORDER[code]
    inv_rows.append([code, desc, cat, unit, opening, rcv, issued, closing, req, reorder, oo, eta, sup, lt])
write("inventory-stock.csv",
      ["Item Code", "Description", "Category", "Unit", "Opening Stock", "Received", "Issued", "Closing Stock",
       "Required for Open Orders", "Reorder Level", "On Order (pending PO)", "Expected Delivery", "Supplier",
       "Lead Time (days)"], inv_rows, "Inventory")

# --------------------------------------------------------------- order status
ORD = [
    ("PO-7781", "Buyer A (EU)", "ST-1101", "Basic T-shirt", 48000, "2026-12-20", "In-house", 100, 72, 40, "Sea", "On track", ""),
    ("PO-7782", "Buyer A (EU)", "ST-1102", "Basic T-shirt (print)", 30000, "2026-12-28", "In-house", 60, 20, 0, "Sea", "At risk", "Print approval pending from buyer"),
    ("PO-8810", "Buyer B (US)", "ST-2204", "Polo shirt", 36000, "2026-12-15", "In-house", 100, 85, 55, "Sea", "On track", ""),
    ("PO-8811", "Buyer B (US)", "ST-2206", "Polo shirt (stripe)", 18000, "2027-01-10", "Expected 2026-12-12", 0, 0, 0, "Sea", "At risk", "Yarn-dyed fabric delayed at mill"),
    ("PO-9902", "Buyer C (UK)", "ST-3307", "Ladies top", 24000, "2026-12-18", "In-house", 100, 64, 30, "Sea", "At risk", "High rework rate on neck binding"),
    ("PO-6604", "Buyer D (EU)", "ST-4410", "Kids trouser", 20000, "2026-12-22", "In-house", 90, 45, 10, "Sea", "At risk", "Line-07 machine breakdown; zipper stock tight"),
    ("PO-5512", "Buyer E (CA)", "ST-5512", "Hoodie", 15000, "2027-01-05", "Partial (60%)", 55, 25, 0, "Sea", "Delayed", "Fleece balance shipment late; PP sample comments open"),
    ("PO-5513", "Buyer E (CA)", "ST-5514", "Hoodie (zip)", 8000, "2027-01-20", "Not booked", 0, 0, 0, "Air (TBC)", "Not started", "Lab dip approval pending"),
]
write("order-status-tracker.csv",
      ["PO No", "Buyer", "Style", "Description", "Order Qty (pcs)", "Ex-Factory Date", "Fabric Status",
       "Cutting %", "Sewing %", "Finishing %", "Ship Mode", "Status", "Comments"], [list(o) for o in ORD], "Orders")

# -------------------------------------------------------------------- costing
cost_rows = [
    ["Fabric: single jersey 160 GSM", "kg per dozen", 2.10, 3.40, 6],
    ["Rib: 1x1 for neck", "kg per dozen", 0.12, 4.10, 6],
    ["Sewing thread", "cone per dozen", 0.15, 1.90, 3],
    ["Main label", "pcs per dozen", 12, 0.025, 2],
    ["Care label", "pcs per dozen", 12, 0.012, 2],
    ["Hang tag", "pcs per dozen", 12, 0.030, 2],
    ["Polybag", "pcs per dozen", 12, 0.015, 2],
    ["Carton (share)", "pcs per dozen", 0.25, 0.85, 0],
    ["CM (cost of making)", "per dozen", 1, 7.20, 0],
    ["Washing / finishing", "per dozen", 1, 0.60, 0],
    ["Testing & inspection", "per dozen", 1, 0.25, 0],
]
for r in cost_rows:
    item, unit, cons, price, wastage = r
    r.append(round(cons * (1 + wastage / 100) * price, 3))
write("style-costing-tshirt.csv",
      ["Cost Item", "Unit", "Consumption", "Unit Price (USD)", "Wastage %", "Cost per Dozen (USD)"],
      cost_rows, "Costing")

# --------------------------------------------------------------- xlsx writer
def col(n):
    s = ""
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def sheet_xml(rows):
    out = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
           '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">',
           '<sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews>',
           '<sheetData>']
    for i, row in enumerate(rows, 1):
        cells = []
        for j, v in enumerate(row, 1):
            ref = f"{col(j)}{i}"
            style = ' s="1"' if i == 1 else ""
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                cells.append(f'<c r="{ref}"{style}><v>{v}</v></c>')
            else:
                cells.append(f'<c r="{ref}" t="inlineStr"{style}><is><t xml:space="preserve">{escape(str(v))}</t></is></c>')
        out.append(f'<row r="{i}">{"".join(cells)}</row>')
    out.append("</sheetData></worksheet>")
    return "".join(out)


def write_xlsx(path, sheets):
    names = list(sheets)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml",
                   '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                   '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                   '<Default Extension="xml" ContentType="application/xml"/>'
                   '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
                   '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
                   + "".join(f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' for i in range(1, len(names) + 1))
                   + "</Types>")
        z.writestr("_rels/.rels",
                   '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>')
        z.writestr("xl/workbook.xml",
                   '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets>'
                   + "".join(f'<sheet name="{escape(n)}" sheetId="{i}" r:id="rId{i}"/>' for i, n in enumerate(names, 1))
                   + "</sheets></workbook>")
        z.writestr("xl/_rels/workbook.xml.rels",
                   '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   + "".join(f'<Relationship Id="rId{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{i}.xml"/>' for i in range(1, len(names) + 1))
                   + f'<Relationship Id="rId{len(names) + 1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>')
        z.writestr("xl/styles.xml",
                   '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
                   '<fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><name val="Calibri"/></font></fonts>'
                   '<fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills>'
                   '<borders count="1"><border/></borders><cellStyleXfs count="1"><xf/></cellStyleXfs>'
                   '<cellXfs count="2"><xf fontId="0"/><xf fontId="1" applyFont="1"/></cellXfs></styleSheet>')
        for i, n in enumerate(names, 1):
            z.writestr(f"xl/worksheets/sheet{i}.xml", sheet_xml(sheets[n]))


write_xlsx(os.path.join(OUT, "sample-rmg-factory-data.xlsx"), SHEETS)
print("written:", sorted(os.listdir(OUT)))
