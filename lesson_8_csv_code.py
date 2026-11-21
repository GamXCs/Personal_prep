import csv
import math 


# use dictionary to map numeric fieldnames to parser functions 
parsers = {'hours': float,
        'attendance': int,
        'actual_score': int}

# helper function to convert numerical rows and do checks
def parse_numeric_fields(record):
    parsed = {} # empty dict to add checked fields

    for field, parser in parsers.items():
        try:
            parsed[field] = parser(record[field])
        except KeyError as exc:
                raise ValueError(f"missing required field: {field}") from exc
        except ValueError as exc:
                raise ValueError(f"invalid {field}: {record[field]!r}") from exc

    if not math.isfinite(parsed["hours"]) or parsed["hours"] < 0:
        raise ValueError("Hours must be finite and nonnegative")
    
    if parsed["attendance"] < 0 or parsed["attendance"] > 100:
        raise ValueError("Attendance must be an integer between 0 and 100")

    if parsed["actual_score"] < 0 or parsed["actual_score"] > 100:
        raise ValueError("Scores must be an integer between 0 and 100")
    
    return parsed

def load_students(csv_path):

    with open(csv_path, newline="") as f:
        reader = csv.DictReader(f)

        # list to add processed dictionaries to
        student_lst = []

        # check csv header
        if reader.fieldnames is None:
            raise ValueError("Header missing from csv")

        # check to make sure headers are in the file
        req_col_names = {'name', 'hours', 'attendance', 'actual_score'}

        if set(reader.fieldnames) != req_col_names:
            raise ValueError("Columns do not match the required schema")

        

        # Reject blank names, negative or non-finite hours, attendance outside 0–100,
        # scores outside 0–100, missing/extra cells, empty data, and invalid numbers.
        for row_num, row in enumerate(reader, start=2):
            # check for extra cells
            if None in row:
                raise ValueError(f"Error: Extra cell found in {row_num}")

            # check for empty values
            if None in row.values():
                raise ValueError(f"Error: Missing value in {row_num}")

            # get name and check for empty name
            name = row["name"].strip()
            if name == "": # handle blank name
                raise ValueError("Error: name row is missing")

            # call helper function to process hours
            parsed_fields = parse_numeric_fields(row)

            # merge the name with the cleaned values
            student_dict = {"name": name}
            student_dict.update(parsed_fields)
            student_lst.append(student_dict) # add dictionaries to list

        # check is csv is empty
        if len(student_lst) == 0:
            raise ValueError("CSV contains no data")
    return student_lst
            
def evaluate_data(student_lst):
    
    # list to store completed students
    evaluated_students = []

    for student in student_lst:
        hours = student['hours']
        attendance = student['attendance']
        evaluated_student = student.copy() # copy student dict
        prediction = (30 + 6 * hours + 0.25 * attendance)
        evaluated_student["prediction"] = prediction
        residual = student['actual_score'] - prediction
        squared_error = residual**2
        evaluated_student['residual'] = residual
        evaluated_student['squared_error'] = squared_error
        evaluated_students.append(evaluated_student)

    return evaluated_students

def student_math_figures(evaluated_students):
    """Report count, MSE, mean residual, within-five count, and the name of the
   largest-squared-error record."""   
    
    total_residual = 0
    total_squared_error = 0
    within_five_count = 0

    if len(evaluated_students) == 0:
        raise ValueError("There are no students listed")
    
    worst_student = evaluated_students[0]

    for student in evaluated_students:
        total_residual += student['residual']
        total_squared_error += student['squared_error']
        if abs(student['residual']) <= 5:
            within_five_count += 1
        if student['squared_error'] > worst_student['squared_error']:
            worst_student = student
    
    # calculate count, mean_residual, worst students name, and mse
    count = len(evaluated_students)
    mean_residual = total_residual / count
    mse = total_squared_error / count
    worst_stu_name = worst_student['name']

    results = {"count": count,
               "mse": mse,
               "mean_residual": mean_residual,
               "within_five_count": within_five_count,
               "worst_student": worst_stu_name}

    return results

   


if __name__ == "__main__":
    csv_path = "lesson-08-student-data.csv"   
    student_lst = load_students(csv_path)
