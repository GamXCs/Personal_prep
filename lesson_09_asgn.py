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
    pass

def report():
    pass


if __name__ == "__main__":
    filename = "scores.csv"
    print(load_data(filename))
