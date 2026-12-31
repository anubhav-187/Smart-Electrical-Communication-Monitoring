
import sqlite3
import pandas as pd
from pathlib import Path
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.formatting.rule import CellIsRule

# File paths
db_path = Path("data/processed/engineering_monitoring.db")
output_dir = Path("reports")
output_dir.mkdir(parents=True, exist_ok=True)

excel_path = output_dir / "engineering_monitoring_report.xlsx"

# Database connection
connection = sqlite3.connect(db_path)

df = pd.read_sql_query(
    "SELECT * FROM transformer_monitoring",
    connection
)

# Sheet 1: Combined Analysis
combined = df.groupby("transformer_id").agg(
    avg_voltage=("voltage_v", "mean"),
    avg_current=("current_a", "mean"),
    avg_temperature=("temperature_c", "mean"),
    avg_load=("load_percent", "mean"),
    avg_latency=("network_latency_ms", "mean"),
    avg_packet_loss=("packet_loss_percent", "mean"),
    avg_uptime=("network_uptime_percent", "mean"),
    high_priority_count=(
        "maintenance_priority",
        lambda x: (x == "HIGH").sum()
    )
).round(2).reset_index()

combined = combined.sort_values(
    "high_priority_count", ascending=False
)

# Sheet 2: Transformer Performance
performance = df.groupby("transformer_id").agg(
    total_records=("transformer_id", "count"),
    avg_temperature=("temperature_c", "mean"),
    max_temperature=("temperature_c", "max"),
    avg_load=("load_percent", "mean"),
    max_load=("load_percent", "max")
).round(2).reset_index()

# Sheet 3: Maintenance Summary
maintenance = (
    df["maintenance_priority"]
    .value_counts()
    .rename_axis("priority")
    .reset_index(name="record_count")
)

# Sheet 4: Communication Analysis
communication = df.groupby("transformer_id").agg(
    avg_latency=("network_latency_ms", "mean"),
    max_latency=("network_latency_ms", "max"),
    avg_packet_loss=("packet_loss_percent", "mean"),
    avg_uptime=("network_uptime_percent", "mean")
).round(2).reset_index()

# Export Excel
with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:

    combined.to_excel(
        writer, sheet_name="Combined Analysis", index=False
    )

    performance.to_excel(
        writer, sheet_name="Transformer Performance", index=False
    )

    maintenance.to_excel(
        writer, sheet_name="Maintenance Summary", index=False
    )

    communication.to_excel(
        writer, sheet_name="Communication Analysis", index=False
    )

    workbook = writer.book

    # Professional formatting
    header_fill = PatternFill(
        start_color="17365D",
        end_color="17365D",
        fill_type="solid"
    )

    header_font = Font(
        bold=True,
        color="FFFFFF",
        size=11
    )

    thin_border = Border(
        bottom=Side(style="thin", color="D9E2F3")
    )

    for worksheet in workbook.worksheets:

        # Header formatting
        for cell in worksheet[1]:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(
                horizontal="center",
                vertical="center"
            )

        worksheet.row_dimensions[1].height = 25

        # Automatic column width
        for column in worksheet.columns:
            max_length = 0
            column_letter = column[0].column_letter

            for cell in column:
                if cell.value is not None:
                    max_length = max(
                        max_length, len(str(cell.value))
                    )

                cell.border = thin_border

            worksheet.column_dimensions[column_letter].width = (
                max_length + 4
            )

        # Freeze header and enable filters
        worksheet.freeze_panes = "A2"
        worksheet.auto_filter.ref = worksheet.dimensions

    # Highlight HIGH priority count in red
    ws = workbook["Combined Analysis"]

    for row in range(2, ws.max_row + 1):
        cell = ws.cell(row=row, column=9)

        if cell.value >= 1:
            cell.fill = PatternFill(
                start_color="FFC7CE",
                end_color="FFC7CE",
                fill_type="solid"
            )
            cell.font = Font(
                color="9C0006",
                bold=True
            )

connection.close()

print("Professional Excel report generated successfully!")
print(f"File location: {excel_path}")
print("Formatting applied to all 4 worksheets.")
