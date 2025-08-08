import csv
from fpdf import FPDF

# Step 1: Write CSV data to a temporary file
def create_csv_file(filename):
    data = [
        ["Name", "Score"],
        ["Alice", 88],
        ["Bob", 76],
        ["Charlie", 93],
        ["Diana", 85],
        ["Ethan", 91]
    ]

    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(data)

# Step 2: Read and analyze CSV data
def read_and_analyze_data(file_path):
    data = []
    total_score = 0

    with open(file_path, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            name = row['Name']
            score = int(row['Score'])
            data.append((name, score))
            total_score += score

    if not data:
        raise ValueError("No data found in CSV file. Please check the file contents.")

    average_score = total_score / len(data)
    return data, average_score

# Step 3: PDF report class
class PDFReport(FPDF):
    def header(self):
        self.set_font("Arial", "B", 16)
        self.cell(0, 10, "Student Score Report", ln=True, align="C")
        self.ln(10)

    def add_data(self, data, average_score):
        self.set_font("Arial", "", 12)
        for name, score in data:
            self.cell(0, 10, f"{name}: {score}", ln=True)
        self.ln(10)
        self.set_font("Arial", "B", 12)
        self.cell(0, 10, f"Average Score: {average_score:.2f}", ln=True)

# Step 4: Main function
def main():
    file_path = "data.csv"

    # Step A: Create CSV file from hardcoded data
    create_csv_file(file_path)

    # Step B: Process CSV and generate PDF
    data, average_score = read_and_analyze_data(file_path)

    print("Data loaded:", data)

    pdf = PDFReport()
    pdf.add_page()
    pdf.add_data(data, average_score)

    pdf.output("automated_report.pdf")
    print("PDF report generated successfully as 'automated_report.pdf'")

if __name__ == "__main__":
    main()