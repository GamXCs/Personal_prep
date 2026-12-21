# Lesson 20 — Vectorized Predictions and Residual Diagnostics

**Canonical position:** first lesson after completed Lesson 13; file number 20 preserves historical Lessons 14–19  
**Module:** Python, NumPy, pandas, and SQL foundations  
**Estimated time:** 60–90 minutes  
**Difficulty:** Intermediate

## Why this lesson is next

Your completed Lesson 13 program parses records, copies each dictionary, and
adds prediction, residual, and squared-error fields in a Python loop. Today you
will express that same transformation with labeled pandas columns. The known
formula and dataset keep the focus on one concept: **vectorized derived columns
preserve row identity when every operation is index-aligned**.

This begins a four-week cycle. The objective is to build a reliable regression
evaluation table in pandas, explain its SQL equivalent, and transfer the
workflow to the diabetes linear-regression project when its files are locally
available. Weeks 1–3 build; week 4 is an independent checkpoint with no new
major concept.

## Learning objectives and prerequisites

You will translate a scalar formula into Series arithmetic; add prediction,
residual, and squared-error columns without a row loop; retain complete
observations; verify known Lesson 13 values; and interpret residual sign.

Prerequisites: completed Lesson 13, DataFrame/Series basics, labeled column
selection, and arithmetic mean.

## Retrieval review

Before opening the example, answer from memory:

- Under `residual = actual - prediction`, what does a negative residual mean?
- Why did Lesson 13 copy a record before adding derived fields?
- Which Lesson 13 record had the largest squared error?
- What should you inspect before arithmetic on two differently indexed Series?

## Tool discovery: labeled vectorized arithmetic

Run the separate small example:

```bash
python3 lesson-20-vectorized-example.py
```

It uses unrelated data. Notice that Series arithmetic produces one result per
aligned row, and assigning the result does not change observation count/order.

For the assignment, translate the known scalar rules directly:

```text
prediction = 30 + 6 * hours + 0.25 * attendance
residual = actual_score - prediction
squared_error = residual * residual
```

Choose the pandas operations yourself. Do not use `iterrows`, `itertuples`,
`apply(axis=1)`, or a Python row loop for these columns.

## Mathematical and ML intuition

For row `i`, residual `r_i = y_i - y_hat_i`. A negative value means the
prediction is above the actual value; a positive value means it is below. Mean
residual measures direction, while mean squared error measures magnitude and
penalizes large misses more strongly.

A residual of `-2` gives squared error `4`; `3` gives `9`. Their mean residual
is `0.5`, but MSE is `6.5`: signs can cancel, squared errors cannot.

Read Google ML Crash Course's [linear regression loss section](https://developers.google.com/machine-learning/crash-course/linear-regression/loss).
Ask why mean residual can be near zero while errors remain large.

## Algorithms, correctness, and complexity

For `n` rows, each derived column is an `O(n)` pass; a fixed three columns are
still `O(n)` overall. Each stored column needs `O(n)` space. Correctness depends
on output indexes and lengths matching the source table, keeping every derived
value attached to its observation. Vectorization does not eliminate the scan;
it expresses it as optimized column operations. In SQL, these are computed
expressions in `SELECT`.

## Integrated coding exercise

Create `lesson_20_pandas_residual_report.py` without a starter, supplied
signatures, or tests. Use `lesson-08-student-data.csv`; do not recreate rows.

First write four comments in your own words: input/output, the three derived
columns, invariants to inspect, and why you chose your pandas operations.

Then:

1. Load the CSV and require exactly `name`, `hours`, `attendance`, and
   `actual_score` (order may differ).
2. Convert numeric columns and reject conversion failures; retain Lesson 13's
   finite/range rules.
3. Add `prediction`, `residual`, and `squared_error` with vectorized arithmetic.
4. Print all eight complete rows with source and derived columns.
5. Print count, MSE, mean residual, within-five count, and the complete
   largest-squared-error row.
6. Use a main guard; computation returns structured data rather than relying on
   printed output.

Stop at the first traceback or wrong checkpoint and preserve complete output.
That first failure is valid evidence for Wednesday debugging.

## Acceptance criteria

- the CSV is read rather than recreated;
- no row loop or row-wise `apply` creates derived columns;
- all eight aligned observations remain;
- count `8`, MSE `4.234375`, mean residual `-1.75`, within-five count `8`, and
  worst complete row `Ben`;
- predictions: Amina `55.5`, Grace `71.25`, Hugo `80.5`;
- the input index matches every derived Series index;
- loading, computation, and presentation have meaningful boundaries;
- submit valid output or the first complete failure.

Do not fit/split a model, introduce scikit-learn, group results, or invent the
absent diabetes-project schema today.

## Wednesday independent practice — November 25

Continue the same `lesson_20_pandas_residual_report.py`; do not start another
assignment. Before each checkpoint, write one comment predicting its shape,
index, or selected values. Run and save after each checkpoint, and stop at the
first mismatch so the failure remains useful for review.

1. Load and validate the source table. Print its shape, ordered labels, and
   index. Minimum submission: the saved script through this checkpoint plus
   its last correct output or first complete traceback.
2. Compute only the vectorized `prediction` Series without assigning it yet.
   Inspect its length and index; verify Amina `55.5`, Grace `71.25`, and Hugo
   `80.5` by label-preserving row selection.
3. Assign `prediction`, then compute and assign `residual` and
   `squared_error`. After every assignment, check that row count, row order,
   and index still match the loaded table.

Only after all three derived columns align should you finish the summary and
complete worst-error row from the original exercise. Do not add SQL, model
fitting, grouping, or another file today.

Retrieval prompts: Why can two Series have equal lengths but still misalign?
What does a negative residual mean here? How is a vectorized computed column
similar to a computed expression in SQL `SELECT`? For `n` rows, explain why
each column operation is `O(n)` time and each stored Series is `O(n)` space.

## Friday project application — November 27

No Lesson 20 submission or local diabetes-project file is available for review,
so continue the same `lesson_20_pandas_residual_report.py`. Do not create a new
lesson, notebook, or replacement diabetes dataset. Today the supplied student
table acts only as a hand-checkable regression-evaluation table while you
practice the workflow that will later transfer to the real project.

Use one 90–120 minute vertical slice:

1. In four brief comments, state the input, output, derived columns, and the
   row-identity invariant. Add one sentence explaining why vectorized Series
   arithmetic is your chosen tool.
2. Load `lesson-08-student-data.csv`; print shape, ordered labels, and index.
   Save and run before continuing.
3. Compute and assign `prediction`, `residual`, and `squared_error` without a
   row loop or row-wise `apply`. After each assignment, verify that the row
   count, order, and index still match the loaded table.
4. Print the eight complete rows. Confirm Amina's prediction is `55.5`,
   Grace's is `71.25`, and Hugo's is `80.5`.
5. Only if the table is correct, return and print the structured summary:
   count `8`, MSE `4.234375`, mean residual `-1.75`, within-five count `8`,
   and Ben's complete row as the largest-squared-error observation.
6. Add three generic transfer notes: where a real model's prediction column
   would enter, why residuals must remain attached to the same observations,
   and which complete row you would inspect first during failure analysis.
   Do not invent diabetes feature names, splits, or model results.

Stop at the first wrong checkpoint or traceback and preserve it. The minimum
review evidence is the saved script through loading plus its last correct
output or first complete failure. If time remains after a correct summary,
answer the retrieval quiz; do not begin SQL or model fitting.

## Monday focused support — November 30

There is still no saved Lesson 20 script or failure to review, so today's goal
is deliberately smaller: make the **input boundary observable**. Continue the
same assignment and create only `lesson_20_pandas_residual_report.py`; do not
start a new lesson, notebook, or diabetes-project substitute.

### One concept: a table contract is evidence you can inspect

Before derived columns are trustworthy, the loaded table must have the expected
rows, labels, and row identity. In pandas, inspect all three parts:

```text
shape  -> how many rows and columns arrived
labels -> which fields arrived
index  -> which row identity each later Series must preserve
```

Equal lengths are not enough: two Series can contain the same number of values
but attach them to different indexes. That would pair a prediction with the
wrong actual score, just as a database join on the wrong key can pair unrelated
records.

### Required 60–90 minute milestone

1. From memory, predict the CSV's shape, required labels, and default index.
2. Create `lesson_20_pandas_residual_report.py` with a main guard and one
   loading/validation function of your own design.
3. Read `lesson-08-student-data.csv`; do not recreate its rows in code.
4. Require exactly `name`, `hours`, `attendance`, and `actual_score` (column
   order may differ). Convert the three numeric columns and preserve conversion
   failure as a clear error rather than silently dropping a row.
5. Print the actual shape, ordered labels, and index. Confirm eight rows, four
   source columns, and one index label per row.
6. Stop and submit the script plus this output. If anything fails, stop at the
   first complete traceback and submit that instead; a failure is useful review
   evidence.

Only if this boundary is correct and time remains, compute an **unassigned**
vectorized `prediction` Series and inspect its length/index. Confirm Amina
`55.5`, Grace `71.25`, and Hugo `80.5`. Do not add residuals, summaries, SQL,
model fitting, or a second file today.

Retrieval check: Why can equal-length Series still misalign? What would SQL use
as a row-identity key? Why should numeric conversion fail visibly? Reading and
validating `n` rows is `O(n)` time, and the loaded table uses `O(n)` space for a
fixed number of columns. A successful minimum submission is the saved loader
through the metadata printout; polished output is not required.

## Wednesday independent debugging — December 2

No new Lesson 20 script or runnable failure is present, so continue this lesson
without adding another artifact. Work independently for 60–90 minutes and stop
at the first incorrect boundary.

### Required checkpoint

Create `lesson_20_pandas_residual_report.py` and:

1. Write, in plain English, the loader's input, output, required labels, and
   failure cases.
2. Load `lesson-08-student-data.csv` inside a function called from a main guard.
3. Require exactly `name`, `hours`, `attendance`, and `actual_score`; column
   order may differ.
4. Convert the three numeric columns with visible failure behavior. Do not drop
   or fill invalid rows silently.
5. Before running, predict the shape, ordered labels, index, and dtypes. Then
   print all four and compare prediction with observation.
6. Save and submit the script plus the last correct output or the first complete
   traceback. Do not work around a failure by opening a second file.

Only if these steps pass, compute an **unassigned** vectorized prediction
Series. Verify that its index equals the table index and check Amina `55.5`,
Grace `71.25`, and Hugo `80.5`. Stop there today: do not add residual,
squared-error, summary, SQL, fitting, or splitting code.

Retrieval review:

1. Why can two Series of equal length still pair the wrong observations?
2. Why should a failed numeric conversion be visible rather than silently
   dropped?
3. What key would SQL need to identify and retain a complete observation?

For `n` rows and a fixed number of columns, loading and conversion take `O(n)`
time and the table occupies `O(n)` space. The review target is the saved loader
and evidence from its first run, not polished formatting.

## Friday project application — December 4

There is still no saved Lesson 20 script or runnable failure to review. Keep
working in the same `lesson_20_pandas_residual_report.py`; do not open SQL, a
new lesson, a notebook, or a substitute diabetes project. Today's project
application is one **observable evaluation-table boundary**: turn the supplied
CSV into a trustworthy pandas table that later model output could safely join.

### Required 90–120 minute vertical slice

1. Spend no more than 10 minutes writing four plain-English comments: input,
   output, required labels, and failure cases. Then create the script and run
   it; do not wait for a polished design.
2. In one function of your own design, read `lesson-08-student-data.csv` and
   require exactly `name`, `hours`, `attendance`, and `actual_score`, regardless
   of order. Reject empty data, blank names, failed numeric conversions,
   non-finite or negative hours, and values outside the existing 0–100 ranges.
3. Return the validated DataFrame. From code called by a main guard, print its
   shape, ordered labels, index, and dtypes. The expected boundary has 8 rows,
   4 source columns, and index labels `0` through `7`.
4. Save and run. If anything differs or raises, stop immediately and preserve
   the complete output or traceback. That saved failure is a successful review
   submission; do not work around it in another file.
5. Only if the boundary passes, create an **unassigned** vectorized prediction
   Series using the stated formula. Prove that its index equals the DataFrame
   index and check Amina `55.5`, Grace `71.25`, and Hugo `80.5`. Stop there.

This is project work because a model-evaluation pipeline is only trustworthy
when features, targets, and predictions retain the same observation identity.
In SQL, the analogous contract is a validated table plus a stable row key
before computed expressions or joins. For `n` fixed-width records, loading and
validation are `O(n)` time and the table is `O(n)` space.

Submit the script plus its exact terminal output or first complete traceback,
time spent, and help used. The minimum acceptable evidence is a nonempty saved
script that reaches its first run. Residuals, summaries, model fitting, and SQL
remain closed until this boundary is reviewed.

## Monday focused concept — December 7

No Lesson 20 script, output, or traceback is present to review, so keep this as
the only active assignment. Today's 60–90 minute concept is **fail-fast schema
validation**: prove one small input contract before attempting calculations.

### Why this concept matters

A pandas program should reject an unexpected table at the boundary instead of
letting a later calculation fail ambiguously. Treat the required column names
as a set for membership validation, while retaining the DataFrame's ordered
labels for observation:

```text
required set == observed set   -> every required field is present, no extras
ordered labels                 -> show the table actually loaded
```

Set comparison is appropriate because CSV column order may differ. For `c`
labels it takes `O(c)` expected time and `O(c)` auxiliary space. Reading the
`n` fixed-width records remains `O(n)` time and `O(n)` table space. In a
database workflow, this is analogous to checking a table schema before running
a query; in an ML workflow, it prevents the wrong feature or target fields from
silently entering evaluation.

### Required milestone

1. Create `lesson_20_pandas_residual_report.py`. Before coding, write four
   short comments stating the input, returned object, exact required labels,
   and the first failure you expect to handle.
2. Implement only one function of your own design that reads
   `lesson-08-student-data.csv` and checks that its label set is exactly
   `name`, `hours`, `attendance`, and `actual_score`.
3. Do not reorder, convert, filter, fill, predict, or summarize yet. Return the
   loaded DataFrame after the label check.
4. From a main guard, print `list(df.columns)` and `df.shape`. The expected
   evidence is four source labels and shape `(8, 4)`.
5. Save and run once. Submit the script and exact output, or the first complete
   traceback. Either is enough for review.

If this passes with time remaining, add only the empty-table check and run
again. Stop there. Numeric conversion, range validation, prediction, residuals,
SQL, and model fitting remain deferred until this saved boundary is reviewed.

Retrieval check: Why is a set comparison suitable for labels but not for row
identity? Why should an unexpected extra column fail at this boundary? What
database metadata describes a table's fields and types?

## Wednesday independent practice — December 9

There is still no Lesson 20 script or first-run evidence to inspect. Continue
the same assignment with one independent 60–90 minute debugging exercise; do
not start prediction or residual work.

### Required attempt

1. Without copying a prior solution, write down the four expected labels and
   predict the exact values of `list(df.columns)` and `df.shape`.
2. Create `lesson_20_pandas_residual_report.py` and implement one function of
   your own design that loads `lesson-08-student-data.csv`.
3. Compare the observed label set with the expected label set. If they differ,
   raise `ValueError` whose message shows both the missing and unexpected
   labels. If they match, return the unchanged DataFrame.
4. In a main guard, print the ordered labels and shape. Stop at the first
   mismatch and save the complete output or traceback.
5. Retrieval test: make one temporary in-memory copy of the labels with
   `actual_score` removed and predict the missing-label diagnostic before
   checking it. Do not edit the supplied CSV.

Acceptance criteria: the saved script reaches a first run; the valid file
reports `['name', 'hours', 'attendance', 'actual_score']` and `(8, 4)`; the
diagnostic distinguishes missing labels from unexpected labels; and the
student submits exact output or the first complete traceback. Set differences
take expected `O(c)` time and `O(c)` auxiliary space for `c` labels. This is
the same fail-fast contract used before an SQL query or an ML evaluation step.

Suggested plan: 10 minutes of retrieval and prediction, 35–50 minutes coding
and debugging, 10 minutes for the negative-label check, and 5–10 minutes to
record output, time spent, and help used. If the valid load succeeds, stop;
numeric conversion, empty-table handling, prediction, residuals, SQL, and
model fitting remain deferred pending review.

## Friday project application — December 11

No Lesson 20 script or first-run evidence is available to review, so do not
advance to calculations or create another artifact. Today's 90–120 minute
project block applies this week's schema-contract skill to the single boundary
that every later regression-evaluation step depends on.

### Deliver one observable boundary

Work only in `lesson_20_pandas_residual_report.py`:

1. In four brief comments, state the CSV input, returned object, exact required
   labels, and how a label mismatch should fail.
2. Write one function of your own design that loads
   `lesson-08-student-data.csv`. Compare the observed label set with exactly
   `name`, `hours`, `attendance`, and `actual_score`.
3. If the sets differ, raise `ValueError` that reports missing and unexpected
   labels separately. Otherwise, return the DataFrame unchanged.
4. From a main guard, print the ordered labels and shape. The valid evidence is
   `['name', 'hours', 'attendance', 'actual_score']` and `(8, 4)`.
5. Without editing the fixture, make one temporary label collection with
   `actual_score` missing and run the same comparison logic. Preserve the
   diagnostic output.
6. Submit the saved script, exact terminal output or first complete traceback,
   time spent, and help used. Stop after this boundary even if it succeeds.

This is a bounded project application: a diabetes evaluation table must prove
its schema before a target or prediction column can be trusted, and a database
query similarly depends on known table metadata. Do not invent the absent
diabetes schema. For `c` columns, set comparison and differences take expected
`O(c)` time and `O(c)` auxiliary space; loading `n` fixed-width rows takes
`O(n)` time and stores `O(n)` data.

Acceptance criteria: one nonempty saved script, one valid-file run, and one
missing-label diagnostic. Numeric conversion, prediction, residuals,
summaries, SQL, fitting, and a new lesson remain deferred until this evidence
is reviewed.

## Independent checkpoint — Monday, December 14

No student-created Lesson 20 script or first-run evidence is present. This is
the fourth week of the current cycle, so use today's 60–90 minutes as an
**independent checkpoint**. It introduces no new concept and supplies no
starter code, signatures, or test file. Continue only in
`lesson_20_pandas_residual_report.py`.

### Checkpoint prompt

Build the smallest runnable program that proves the CSV's schema boundary:

- read `lesson-08-student-data.csv` with pandas;
- accept exactly `name`, `hours`, `attendance`, and `actual_score`, regardless
  of order;
- when labels differ, report missing and unexpected labels separately;
- for the valid file, print the ordered labels and shape;
- without editing the CSV, demonstrate one missing-label case using a temporary
  in-memory label collection.

Before coding, write your predicted valid output and the missing label you
expect the diagnostic to report. Choose your own program structure and pandas
operations. Do not consult the earlier dated scaffolds until after your first
run; the purpose is to measure retrieval and independent tool selection.

### Acceptance evidence

Submit all of the following:

1. the nonempty saved script;
2. exact output from the valid run or the first complete traceback;
3. the missing-label diagnostic if the valid run succeeds;
4. two sentences explaining why set comparison fits schema membership but not
   row identity;
5. time spent and help or documentation used.

The valid evidence should show
`['name', 'hours', 'attendance', 'actual_score']` and `(8, 4)`. Stop after the
schema boundary even if it succeeds. Numeric conversion, predictions,
residuals, summaries, SQL, model fitting, and a new artifact remain closed
until this checkpoint evidence is reviewed.

For `c` column labels, expected set comparison time is `O(c)` with `O(c)`
auxiliary space. Loading `n` fixed-width rows is `O(n)` time and the DataFrame
uses `O(n)` space. In database terms this checks table metadata before a query;
in ML terms it keeps an incorrect evaluation schema from reaching later
calculations.

Suggested timebox: 10 minutes prediction and decomposition, 35–50 minutes
implementation/debugging, 10 minutes for the negative case, and 5–10 minutes
to record the evidence. If blocked, submit the first complete failure instead
of opening another file.

## Retrieval-practice quiz

1. What does a negative residual mean under `actual - prediction`?
2. Why do mean residual and MSE answer different questions?
3. Does vectorization change asymptotic time from `O(n)`?
4. What alignment property makes a worst-error row trustworthy?
5. What SQL clause can contain computed prediction/residual expressions?

## Quiz answers

1. Prediction exceeds actual value.
2. Signed errors cancel; squares measure nonnegative magnitude.
3. No.
4. Source and derived fields retain the same row index.
5. `SELECT`.

## Suggested 60–90 minute plan

- 0–8: retrieval and predict three known values.
- 8–18: run the example; inspect indexes/shapes.
- 18–28: write decomposition and tool rationale.
- 28–65: implement, running after load and each derived column.
- 65–78: return/verify the structured summary.
- 78–90: reading, quiz, submission notes.

## Submission checklist

- `lesson_20_pandas_residual_report.py`;
- decomposition and tool-choice rationale;
- valid output or first complete failure;
- quiz answers;
- time spent, help used, and Wednesday review target.
