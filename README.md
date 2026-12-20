# Student Academic Performance Analyzer

A beginner-friendly Python project that analyzes student marks from a CSV file using **NumPy, Pandas, and Matplotlib**.

## Features
- Loads student data from a CSV file.
- Detects and reports missing values.
- Calculates total marks, average, percentage, and grade.
- Displays class and subject-wise insights.
- Creates three charts: student averages, subject averages, and grade distribution.
- Exports a detailed CSV report.

## Project files
- `main.py` — main Python application
- `students.csv` — sample dataset (includes one missing mark for testing)
- `requirements.txt` — required Python libraries
- `output/` — generated charts and report after running the program

## CSV format
Your CSV should contain a `Student_Name` column and one or more subject columns. Each subject is assumed to be out of 100.

Example:
```csv
Student_Name,Maths,Science,English
Aarav,85,78,90
Diya,92,88,95
```

## Run in VS Code
1. Install Python.
2. Open this project folder in VS Code.
3. Open the terminal in VS Code.
4. Install libraries:
   ```bash
   pip install -r requirements.txt
   ```
5. Run:
   ```bash
   python main.py
   ```
6. To use another CSV:
   ```bash
   python main.py path/to/your_file.csv
   ```

## Run in Google Colab
1. Upload `main.py` and your CSV, or paste the code into a notebook cell.
2. Install libraries if needed:
   ```python
   !pip install numpy pandas matplotlib
   ```
3. Run the script or adapt the final section to use your uploaded CSV.

## Grade scale used
| Percentage | Grade |
|---|---|
| 90–100 | A+ |
| 80–89 | A |
| 70–79 | B |
| 60–69 | C |
| 50–59 | D |
| 35–49 | E |
| Below 35 | F |

## Important assumptions
- Every subject is out of 100.
- The percentage is the mean of available subject marks. Missing marks are excluded from that student's average, and missing-value counts are shown separately.
- This is a learning/demo project. Check your institution's grading rules before using it for official results.

## Suggested GitHub repository description
Python project to analyze student academic performance using NumPy, Pandas, and Matplotlib.
