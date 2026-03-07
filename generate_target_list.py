import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()

# --- Sheet 1: Target List by End Market ---
ws = wb.active
ws.title = "Target List by End Market"

header_font = Font(bold=True, color="FFFFFF", size=11)
header_fill = PatternFill(start_color="2F5233", end_color="2F5233", fill_type="solid")
green_fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
thin_border = Border(
    left=Side(style="thin"), right=Side(style="thin"),
    top=Side(style="thin"), bottom=Side(style="thin")
)

headers = ["End Market", "Modality Target", "Category", "GTM Priority"]
for col, h in enumerate(headers, 1):
    cell = ws.cell(row=1, column=col, value=h)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal="center")
    cell.border = thin_border

data = [
    ("Acute", "X-Ray / Fluoroscopic Unit", "Imaging", 1),
    ("Acute", "Scope Flexible", "Surgical / Endoscopy", 1),
    ("Acute", "Mammography", "Imaging", 1),
    ("Acute", "MRI", "Imaging", 1),
    ("Acute", "Laser", "Surgical", 1),
    ("Ambulatory", "X-Ray / Fluoroscopic Unit", "Imaging", 2),
    ("Ambulatory", "Phacoemulsifier", "Ophthalmology / Surgical", 2),
    ("Ambulatory", "Scope Flexible", "Surgical / Endoscopy", 2),
    ("Ambulatory", "Laser", "Surgical", 2),
    ("Ambulatory", "Microscope", "Surgical / Diagnostic", 2),
    ("State Government", "Telephone System", "IT / Telecom", 4),
    ("State Government", "Copier", "Office Equipment", 4),
    ("State Government", "Ventilator", "Medical / Emergency", 4),
    ("State Government", "Mass Spectrometer", "Lab / Analytical", 4),
    ("State Government", "Printer", "Office Equipment", 4),
    ("State Government", "Analyzer", "Lab / Analytical", 4),
    ("State Government", "X-Ray Unit", "Imaging", 4),
    ("State Government", "Server", "IT Infrastructure", 4),
    ("State Government", "Elevator", "Facilities", 4),
    ("State Government", "Wheelchair", "Durable Medical Equipment", 4),
    ("Federal Government", "Mass Spectrometer", "Lab / Analytical", 3),
    ("Federal Government", "Analyzer", "Lab / Analytical", 3),
    ("Federal Government", "Centrifuge", "Lab", 3),
    ("Federal Government", "Thermal Cycler", "Lab / Molecular Biology", 3),
    ("Federal Government", "Microscope", "Lab / Research", 3),
    ("Fed Gov Healthcare", "MRI", "Imaging", 1),
    ("Fed Gov Healthcare", "X-Ray / Fluoroscopic Unit", "Imaging", 1),
    ("Fed Gov Healthcare", "Scope Flexible", "Surgical / Endoscopy", 1),
    ("Fed Gov Healthcare", "Analyzer", "Lab / Diagnostic", 1),
    ("Fed Gov Healthcare", "Injector Contrast Media", "Imaging Accessory", 1),
    ("Life Sciences", "Mass Spectrometer", "Analytical", 3),
    ("Life Sciences", "Flow Cytometer", "Cell Analysis", 3),
    ("Life Sciences", "Microscope", "Research / Pathology", 3),
    ("Life Sciences", "Analyzer", "Analytical", 3),
    ("Life Sciences", "Tissue Processor", "Histology / Pathology", 3),
]

for row_idx, (market, modality, category, priority) in enumerate(data, 2):
    ws.cell(row=row_idx, column=1, value=market).border = thin_border
    ws.cell(row=row_idx, column=2, value=modality).border = thin_border
    ws.cell(row=row_idx, column=3, value=category).border = thin_border
    p_cell = ws.cell(row=row_idx, column=4, value=priority)
    p_cell.border = thin_border
    p_cell.alignment = Alignment(horizontal="center")

# Highlight rows with green for high-priority modalities (priority 1 or 2)
for row_idx, (market, modality, category, priority) in enumerate(data, 2):
    if priority <= 2:
        for col in range(1, 5):
            ws.cell(row=row_idx, column=col).fill = green_fill

ws.column_dimensions["A"].width = 22
ws.column_dimensions["B"].width = 28
ws.column_dimensions["C"].width = 28
ws.column_dimensions["D"].width = 14

# --- Sheet 2: Cross-Market Asset Themes ---
ws2 = wb.create_sheet("Cross-Market Themes")

headers2 = ["Asset Theme", "End Markets Present", "Strategic Implication"]
for col, h in enumerate(headers2, 1):
    cell = ws2.cell(row=1, column=col, value=h)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal="center", wrap_text=True)
    cell.border = thin_border

themes = [
    ("Imaging (MRI, X-Ray, Fluoro, Mammo)", "Acute, Ambulatory, Fed Gov Healthcare", "Core strength — bundle as 'Imaging Suite Maintenance' offering"),
    ("Flexible Scopes", "Acute, Ambulatory, Fed Gov Healthcare", "High-growth due to infection control focus; differentiated offering"),
    ("Lab Analytical (Mass Spec, Analyzer)", "State Gov, Federal Gov, Life Sciences", "Largest cross-market opportunity — build unified lab services vertical"),
    ("Surgical (Laser, Phaco, Microscope)", "Acute, Ambulatory", "ASC-focused bundle opportunity"),
    ("IT / Facilities (Servers, Copiers, Elevators)", "State Government", "Demonstrates breadth; differentiation for public-sector RFPs"),
]

for row_idx, (theme, markets, implication) in enumerate(themes, 2):
    ws2.cell(row=row_idx, column=1, value=theme).border = thin_border
    ws2.cell(row=row_idx, column=2, value=markets).border = thin_border
    c = ws2.cell(row=row_idx, column=3, value=implication)
    c.border = thin_border
    c.alignment = Alignment(wrap_text=True)

ws2.column_dimensions["A"].width = 38
ws2.column_dimensions["B"].width = 38
ws2.column_dimensions["C"].width = 55

# --- Sheet 3: GTM Priority Summary ---
ws3 = wb.create_sheet("GTM Priority Summary")

headers3 = ["Priority", "End Market(s)", "Focus", "Rationale"]
for col, h in enumerate(headers3, 1):
    cell = ws3.cell(row=1, column=col, value=h)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal="center", wrap_text=True)
    cell.border = thin_border

priorities = [
    (1, "Acute + Fed Gov Healthcare", "Imaging", "Highest asset value, strongest existing capabilities, clear ROI story"),
    (2, "Ambulatory", "Surgical / Ophthalmology", "Fastest-growing end market, underserved by managed services"),
    (3, "Federal Gov + Life Sciences", "Lab Analytical", "High-margin, compliance-driven, natural cross-sell between segments"),
    (4, "State Government", "Broad Portfolio", "Leverage existing contracts for steady growth across diverse modalities"),
]

for row_idx, (pri, markets, focus, rationale) in enumerate(priorities, 2):
    ws3.cell(row=row_idx, column=1, value=pri).border = thin_border
    ws3.cell(row=row_idx, column=1).alignment = Alignment(horizontal="center")
    ws3.cell(row=row_idx, column=2, value=markets).border = thin_border
    ws3.cell(row=row_idx, column=3, value=focus).border = thin_border
    c = ws3.cell(row=row_idx, column=4, value=rationale)
    c.border = thin_border
    c.alignment = Alignment(wrap_text=True)

ws3.column_dimensions["A"].width = 10
ws3.column_dimensions["B"].width = 30
ws3.column_dimensions["C"].width = 25
ws3.column_dimensions["D"].width = 60

wb.save("/home/user/test-repo/remi-group-target-list.xlsx")
print("Excel file created successfully.")
