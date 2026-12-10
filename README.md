# Simple Data Analyzer

Simple Data Analyzer is a Flask web application created for the final Python project.

The website uses the instructor-provided Student Performance dataset. It allows users to view student records, search by Student ID, filter records, sort data, view statistical summaries, generate charts, and export filtered records to a CSV file.

## Required Software

- Python 3
- Visual Studio Code or another code editor
- A web browser

## Python Libraries

The project uses:

- Flask
- Matplotlib

Install the required packages with:

pip install -r requirements.txt

## Dataset

The dataset file is located in:

data/Student_Performance_Dataset.csv

The dataset contains 200 student records and 10 attributes.

## How to Run

1. Extract the project ZIP folder.
2. Open the project folder in Visual Studio Code.
3. Open the Terminal.
4. Install the dependencies:

pip install -r requirements.txt

5. Run the application:

py app.py

6. Open the following address in a web browser:

http://127.0.0.1:5000

## Website Pages

- Home
- Data
- Analysis

## Main Features

- Display the student performance dataset
- Search records by Student ID
- Filter by Program
- Filter by Academic Year
- Filter by Grade
- Sort by Overall Score, Attendance, or Study Hours
- Reset filters and display all records
- Display statistical summaries
- Generate three data visualizations
- Export filtered records to CSV
- Display validation and no-result messages

## Data Visualizations

The Analysis page includes:

- Average Performance by Program
- Grade Distribution
- Study Hours vs. Overall Score

## Export

Filtered records can be downloaded by clicking the Export CSV button on the Data page.

The downloaded file is named:

filtered_student_records.csv

## Known Limitations

The application runs locally and is not deployed online.

The dataset must remain in the data folder with the correct file name for the application to load it successfully.