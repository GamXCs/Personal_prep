import csv
"""Open the CSV only once.
Use csv.DictReader.
Require the columns Name and Score.
Convert every score to an integer.
Reject an empty data file with a clear error.
Reject a missing/blank name or a non-integer score with a message that
identifies the data row.
Produce a report containing:
number of valid students;
mean score, rounded to two decimal places;
highest-scoring student's name and score;
names of students scoring strictly above the mean, in input order;
counts in these bands: 90–100, 80–89, 70–79, and below 70.
Put the substantial logic in at least three meaningful functions.
Print the report only when the file is run as a program."""

def load_data(filename):
    # open file
    with open(filename, 'r') as file:
        reader = csv.DictReader(file)

        # require name and score cols
        if reader.fieldnames is None:
            raise ValueError("Header is empty")

        required_cols = {'Name', 'Score'}
        if required_cols != set(reader.fieldnames):
            raise ValueError("Columns do not match required schema")

        # convert scores to type int
        student_info = []

        for row_no, row in enumerate(reader, start=2):
            # check for empty/missing name
            if row["Name"] is None:
                raise ValueError(f"Name is missing in row {row_no}")
            
            name = row['Name'].strip()

            # check for empty score
            if row["Score"] is None:
                raise ValueError(f"Score is missing in row {row_no}")
            try:
                score = int(row["Score"])
            except ValueError:
                raise ValueError(f"Row {row_no}: '{row['Score']}' is not a valid integer")

            # check for blank/empty names
            if name == "":
                raise ValueError(f"{name} is blank in row {row_no}")

            # make sure scores are between 0 - 100
            if score < 0 or score > 100:
                raise ValueError(f"Score must be an integer between 0 - 100. Error in row {row_no}")

            student_info.append({"Name": name, "Score":score})

        # check for empty dataset
        if len(student_info) == 0:
            raise ValueError("Empty dataset")
            
    return student_info

def process_data(student_info):
    """get total num of students
        mean score
        highest score/name and score
        names of students above mean
        num of students in each range"""
    count = len(student_info)

    # get scores
    max_student = student_info[0] # store 1st student as max
    score_tally = 0
    for student in student_info:
        score_tally += student["Score"]
        if student["Score"] > max_student["Score"]:
            max_student = student
    # mean
    mean = score_tally / count
    
    # get students above the mean
    # count num of students within each range
    ninety_plus_count = 0
    eighty_plus_count = 0
    seventy_plus_count = 0
    below_seventy_count = 0
    above_mean = []
    for student in student_info:
        if student["Score"] > mean:
            above_mean.append(student["Name"])
        if student["Score"] >= 90 and student["Score"] <= 100:
            ninety_plus_count += 1
        elif student["Score"] >= 80 and student["Score"] < 90:
            eighty_plus_count += 1
        elif student["Score"] >= 70 and student["Score"] < 80:
            seventy_plus_count += 1
        else:
            below_seventy_count += 1

    # return summary
    summary = {"Count": count,
               "mean": mean,
               "max_student": max_student,
               "above_mean": above_mean,
               "ninety_plus_count": ninety_plus_count,
               "eighty_plus_count": eighty_plus_count,
               "seventy_plus_count": seventy_plus_count,
               "below_seventy_count": below_seventy_count}
    return summary




def report():
    pass


if __name__ == "__main__":
    filename = "scores_valid.csv"
    student_info = load_data(filename)
    # print(student_info)
    process_data(student_info)
    
    