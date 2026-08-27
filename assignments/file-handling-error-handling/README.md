# 📘 Assignment: File Handling & Error Handling

## 🎯 Objective

Practice reading and writing text files and handling runtime errors gracefully using `try`/`except` in Python.

## 📝 Tasks

### 🛠️	Write and Read a Grade Log

#### Description
Write a function called `save_grades()` that writes a list of student names and grades to a text file, and a function `load_grades()` that reads them back.

#### Requirements
Completed program should:

- Write each `name,grade` pair on its own line in `grades.txt`
- Read the file back and return a list of `(name, grade)` tuples
- Example line in file:
  `Alice,92`

### 🛠️	Handle Missing Files

#### Description
Update `load_grades()` so it handles the case where `grades.txt` does not exist.

#### Requirements
Completed program should:

- Use `try`/`except` to catch a `FileNotFoundError`
- Print a friendly message such as `No grade log found. Starting fresh.`
- Return an empty list instead of crashing

### 🛠️	Validate Grade Data

#### Description
Write a function called `parse_grade_line()` that safely converts a line of text into a `(name, grade)` tuple.

#### Requirements
Completed program should:

- Split the line on the comma and convert the grade to an integer
- Use `try`/`except` to catch a `ValueError` for malformed lines (e.g. missing comma or non-numeric grade)
- Skip invalid lines and print a warning message instead of crashing
- Example usage:
  ```python
  print(parse_grade_line("Alice,92"))     # ("Alice", 92)
  print(parse_grade_line("Bob,ninety"))   # Warning printed, returns None
  ```

### 🛠️	Build a Grade Report (Stretch Goal)

#### Description
Write a function called `generate_report()` that reads `grades.txt` and writes a summary report to `report.txt`.

#### Requirements
Completed program should:

- Calculate the class average, highest grade, and lowest grade
- Write the summary to `report.txt` in a clearly formatted layout
- Handle an empty grade list without crashing (e.g. print "No grades available")
