import os
import datetime

# Saves the final report to a text file inside the reports folder
def save_report(student_name, report):
    if not os.path.exists("reports"):
        os.mkdir("reports")

    timestamp = datetime.datetime.now().strftime("%d_%m_%Y_%H_%M_%S")
    safe_name = student_name.replace(" ", "_")
    filename = f"reports/{safe_name}_Interview_Report_{timestamp}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("Mock Interview Report\n")
        file.write(f"Author: Sanika More\n\n")
        file.write(report)

    print("Report saved successfully:", filename)
    return filename