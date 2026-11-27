import random
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

group_size = 23
days = 365
trials = 500

print("Birthday Problem Simulation")
print("Group Size:", group_size)
print("Number of Trials:", trials)

probability = 1.0

for i in range(group_size):
    probability = probability * (days - i) / days

exact_probability = 1 - probability

print("\nPart 1 - Exact Probability")
print("Exact Probability:", exact_probability)
print("Percentage:", round(exact_probability * 100, 2), "%")

birthdays = []

for i in range(group_size):
    birthday = random.randint(1, days)
    birthdays.append(birthday)

print("\nGenerated Birthdays:")
print(birthdays)

if len(birthdays) != len(set(birthdays)):
    print("Shared birthday found")
else:
    print("No shared birthday found")

shared_count = 0

for trial in range(trials):
    birthdays = []

    for i in range(group_size):
        birthday = random.randint(1, days)
        birthdays.append(birthday)

    if len(birthdays) != len(set(birthdays)):
        shared_count += 1

estimated_probability = shared_count / trials

print("\nPart 2 - Simulation Results")
print("Total Trials:", trials)
print("Shared Birthday Groups:", shared_count)
print("No Shared Birthday Groups:", trials - shared_count)
print("Estimated Probability:", estimated_probability)
print("Percentage:", round(estimated_probability * 100, 2), "%")

original_shared_count = shared_count
original_no_shared_count = trials - shared_count
original_probability = estimated_probability
original_trials = trials
original_group_size = group_size

people = 1
probability = 1.0

while True:
    probability = probability * (days - people + 1) / days

    result = 1 - probability

    if result > 0.5:
        break

    people += 1

print("\nPart 3 - Minimum Group Size")
print("Minimum Group Size:", people)
print("Exact Probability:", result)
print("Percentage:", round(result * 100, 2), "%")

print("\nPart 4 - Simulation Confirmation")

group_sizes = [22, 23]
trials = 500

simulation_results = []

for size in group_sizes:
    shared_count = 0

    for trial in range(trials):
        birthdays = []

        for i in range(size):
            birthday = random.randint(1, days)
            birthdays.append(birthday)

        if len(birthdays) != len(set(birthdays)):
            shared_count += 1

    estimated_probability = shared_count / trials

    print("\nGroup Size:", size)
    print("Total Trials:", trials)
    print("Shared Birthday Groups:", shared_count)
    print("No Shared Birthday Groups:", trials - shared_count)
    print("Estimated Probability:", estimated_probability)
    print("Percentage:", round(estimated_probability * 100, 2), "%")

    simulation_results.append([
        size,
        trials,
        shared_count,
        trials - shared_count,
        estimated_probability,
        estimated_probability
    ])

wb = Workbook()

ws = wb.active
ws.title = "Birthday Results"

ws.append([
    "Group Size",
    "Total Trials",
    "Shared Birthday Groups",
    "No Shared Birthday Groups",
    "Estimated Probability",
    "Percentage"
])

for row in simulation_results:
    ws.append(row)

for cell in ws["F"][1:]:
    cell.number_format = "0.00%"

ws2 = wb.create_sheet("Probability Comparison")

ws2.append([
    "Group Size",
    "Exact Probability",
    "Simulated Probability",
    "Absolute Difference"
])

for row in simulation_results:
    size = row[0]
    simulated = row[4]

    probability = 1.0

    for i in range(size):
        probability *= (days - i) / days

    exact = 1 - probability
    difference = abs(exact - simulated)

    ws2.append([
        size,
        exact,
        simulated,
        difference
    ])

for row in ws2.iter_rows(
    min_row=2,
    min_col=2,
    max_col=4
):
    for cell in row:
        cell.number_format = "0.00%"

chart = BarChart()

chart.title = "Birthday Probability Comparison"
chart.x_axis.title = "Group Size"
chart.y_axis.title = "Probability"

chart.type = "col"
chart.style = 10

chart.width = 20
chart.height = 12

data = Reference(
    ws2,
    min_col=2,
    max_col=3,
    min_row=1,
    max_row=ws2.max_row
)

categories = Reference(
    ws2,
    min_col=1,
    min_row=2,
    max_row=ws2.max_row
)

chart.add_data(data, titles_from_data=True)
chart.set_categories(categories)

chart.y_axis.numFmt = "0%"
chart.y_axis.scaling.min = 0
chart.y_axis.scaling.max = 1

ws2.add_chart(chart, "F2")

ws3 = wb.create_sheet("500 Trial Simulation")

ws3.append(["Description", "Result"])

ws3.append(["Group Size", original_group_size])
ws3.append(["Total Trials", original_trials])
ws3.append(["Shared Birthday Groups", original_shared_count])
ws3.append(["No Shared Birthday Groups", original_no_shared_count])
ws3.append(["Exact Probability", exact_probability])
ws3.append(["Estimated Probability", original_probability])

ws3.append([
    "Absolute Difference",
    abs(exact_probability - original_probability)
])

ws3["B6"].number_format = "0.00%"
ws3["B7"].number_format = "0.00%"
ws3["B8"].number_format = "0.00%"

header_fill = PatternFill(
    fill_type="solid",
    fgColor="17365D"
)

header_font = Font(
    bold=True,
    color="FFFFFF",
    size=12
)

thin_border = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin")
)

for sheet in wb.worksheets:

    for cell in sheet[1]:
        cell.fill = header_fill
        cell.font = header_font

        cell.alignment = Alignment(
            horizontal="center",
            vertical="center",
            wrap_text=True
        )

    for row in sheet.iter_rows():
        for cell in row:
            cell.border = thin_border

            cell.alignment = Alignment(
                horizontal="center",
                vertical="center",
                wrap_text=True
            )

    sheet.row_dimensions[1].height = 35
    sheet.freeze_panes = "A2"

for sheet in wb.worksheets:

    for column in sheet.columns:

        max_length = 0
        column_letter = column[0].column_letter

        for cell in column:

            if cell.value is not None:

                max_length = max(
                    max_length,
                    len(str(cell.value))
                )

        sheet.column_dimensions[column_letter].width = min(
            max_length + 5,
            35
        )

ws3.column_dimensions["A"].width = 35
ws3.column_dimensions["B"].width = 20

wb.save("birthday_results_final.xlsx")

print("\n==========================================")
print("Excel file created successfully!")
print("Probability comparison chart added!")
print("500 Trial Simulation worksheet added!")
print("Excel formatting completed!")
print("Task 2 completed successfully!")
print("==========================================")