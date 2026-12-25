# Lesson 14 — Designing Pipeline State Before Writing the Loop

**Module:** Week 2 — Regression workflow and honest evaluation  
**Estimated time:** 65–80 minutes  
**Difficulty:** Intermediate core Python reinforcement

## Why this lesson now

Lesson 14 builds on the [Lesson 9 assignment](lesson-09-single-pass-csv-pipelines.md).
Use your existing [score pipeline](lesson_09_score_pipeline.py) and define the state
that each valid row updates, then keep loading, summarizing, and presentation
separate. The goal is to unblock implementation without supplying signatures,
tests, or the solution.

## Learning objectives

By the end, you should be able to:

1. translate report requirements into explicit accumulator state;
2. distinguish row validation from dataset aggregation;
3. state and use a loop invariant for a streaming summary;
4. explain why feature/label validation changes downstream model reliability;
5. analyze the time and space costs of streaming versus storing records.

## Prerequisites and retrieval

You need loops, functions, dictionaries, `csv.DictReader`, integer conversion,
means, and the Lesson 9 specification. Before continuing, answer from memory:

- What type does `DictReader` initially give every cell value?
- Which two values are sufficient to compute a mean after one traversal?
- Why should a computation function return a report instead of printing it?

## Python instruction: make state visible

Run:

```bash
python3 lesson-14-state-example.py
```

The example incrementally summarizes response times. It uses a dictionary as a
named state record. After each item, every field has a specific meaning; this
is easier to reason about than unrelated variables whose contracts are unclear.

For the score pipeline, first make a private planning table like this—replace
the question marks yourself before coding:

| Required output | State needed during the loop | Update rule |
|---|---|---|
| count | `count` | `count + 1` |
| mean | ? | ? |
| highest student | ? | ? |
| score bands | ? | ? |
| above-mean names | ? | notice the dependency |

The last row is the important design wrinkle: whether a score is above the
final mean is unknown until the total and count are known. You may still open
the file only once while storing validated name/score records for a later
in-memory traversal. “Open once” does not mean “perform every possible result
in one loop.” State only that your implementation actually needs.

## Mathematics: accumulator invariant

Let $x_1, x_2, \ldots, x_k$ mean the first $k$ valid scores.

After processing those scores, store this state:

$$
\begin{aligned}
C_k &= k \\
S_k &= \sum_{i=1}^{k} x_i
\end{aligned}
$$

Plain-language version:

```text
count = number of valid scores processed so far
total = score_1 + score_2 + ... + score_k
```

When the next score, $x_{k+1}$, arrives, update both values:

$$
\begin{aligned}
C_{k+1} &= C_k + 1 \\
S_{k+1} &= S_k + x_{k+1}
\end{aligned}
$$

Equivalent Python-shaped version:

```text
count = count + 1
total = total + next_score
```

### Worked example: `87, 92, 75`

| Scores processed | `count` | `total` |
|---|---:|---:|
| none | 0 | 0 |
| 87 | 1 | 87 |
| 87, 92 | 2 | 179 |
| 87, 92, 75 | 3 | 254 |

The final mean is:

$$
\text{mean} = \frac{S_3}{C_3} = \frac{254}{3} \approx 84.67
$$

```text
mean = total / count = 254 / 3 = 84.67
```

The **invariant** is the promise that remains true after every valid row:

> `count` equals the number of processed scores, and `total` equals their sum.

It is true before the loop (`0` scores, total `0`), each update keeps it true,
and therefore it is still true when the loop ends.

## Machine-learning connection

A data loader establishes the contract for the matrix of features $X$ and
target vector $y$. If one row is silently skipped from only one structure,
the model can train on mismatched examples. If an out-of-range score is
accepted, reported loss or baseline statistics may describe invalid data.
Validation is therefore part of model correctness, not cosmetic cleanup.

The dataset mean is also a constant-prediction baseline. An incorrect running
sum changes that baseline and can make a later model look artificially better
or worse.

## Algorithms and data structures: state-size tradeoff

A streaming count/sum/maximum scan visits each of $n$ rows once:

- time: $O(n)$;
- auxiliary space: $O(1)$ for those summaries;
- correctness: the accumulator and maximum invariants hold after every row.

The above-mean name list requires knowledge of the final mean. Storing $n$
validated records uses $O(n)$ space and allows an $O(n)$ in-memory second
scan, for total $O(n)$ time. Reopening the file is unnecessary. This is a
reasonable tradeoff when the output depends on a statistic learned only at the
end.

## Technical reading

Read Python's [`csv.DictReader` documentation](https://docs.python.org/3/library/csv.html#csv.DictReader)
and the short section on [`if __name__ == "__main__"`](https://docs.python.org/3/library/__main__.html#idiomatic-usage).

Guiding questions:

1. Where does `DictReader` obtain field names by default?
2. What happens to extra or missing fields in a row?
3. Why should reusable functions avoid doing work merely because their module
   was imported?
4. Which validation belongs at the raw-row boundary, and which checks require
   the complete dataset?

## Integrated coding exercise: complete Lesson 9

Review your existing `lesson_09_score_pipeline.py` against the
[Lesson 9 behavioral specification](lesson-09-single-pass-csv-pipelines.md)
and use it for the Lesson 14 exercise.

Before coding, write down:

1. the input and output contract of at least three meaningful responsibilities;
2. the accumulator state and meaning of every field;
3. the order in which header validation, row validation, aggregation, and
   formatting occur.

Then implement independently. The program must open `scores.csv` once with
`DictReader`, validate required columns and each row with row-number context,
reject scores outside `0..100`, reject empty data, compute the Lesson 9 report,
and print only under a main guard.

### Acceptance criteria

On the supplied file, the output includes: count `7`, mean `84.29`, highest
`Emma (98)`, above-mean names `Alice, Bob, Emma, Grace`, and band counts `2, 3,
1, 1` from highest to lowest band. In addition:

- the file is opened exactly once;
- at least three meaningful functions separate responsibilities;
- blank names, invalid integers, out-of-range scores, missing headers, and no
  data produce clear errors;
- computation returns data rather than depending on mutable globals;
- row order never breaks name/score alignment.

### Optional stretch goals

- Accept a path from `sys.argv`.
- Add a median and explain its additional state or sorting cost.
- Demonstrate that reordered CSV columns do not change the report.

## Retrieval-practice quiz

1. What invariant connects `count` and `total` to processed rows?
2. Why can above-mean names require a second in-memory traversal?
3. Does a second list traversal violate the “open once” rule?
4. What are the time and space costs when validated records are stored?
5. Give one ML consequence of feature/label misalignment.

## Quiz answers

1. After $k$ valid rows, `count == k` and `total` is their sum.
2. The final mean is unknown until all scores have contributed.
3. No. The CSV can be read once and the stored records traversed afterward.
4. $O(n)$ time and $O(n)$ auxiliary space.
5. A feature row can be paired with the wrong target, invalidating training or
   evaluation.

## Suggested 65–80 minute study plan

- 0–8: retrieval questions and run the example.
- 8–18: read the state table, invariant, and Lesson 9 acceptance criteria.
- 18–25: write the responsibility and accumulator plan.
- 25–60: implement and debug `lesson_09_score_pipeline.py`.
- 60–68: run one valid and one malformed-input case.
- 68–75: reading and quiz.
- 75–80: save the reflection and terminal evidence.

## Wednesday independent debugging — December 16

The existing `lesson_09_score_pipeline.py` already separates loading,
reporting, and presentation and computes the expected report for the seven
valid records. Do not rewrite those functions or start another lesson. Today,
work only on the first incomplete contract: a rejected score must explain
which data row failed and why.

Use this 60–90 minute sequence:

1. Before editing, run the program with the committed `scores.csv`. Record the
   first complete traceback and identify the raw value and CSV data-row number
   that caused it. Remember that the header is not data row 1.
2. In `load_scores`, make a non-integer `Score` raise a clear `ValueError` that
   includes the data-row number and rejected text. Preserve the original
   exception as the cause rather than silently skipping the row.
3. At the same row-validation boundary, reject integer scores outside
   `0..100`, again including row context. Do not change `scores.csv` to make the
   program pass.
4. Run the malformed path again and save its complete error output. Then run
   the same loader/report/formatter with the existing `scores_valid.csv` and
   save the valid report. It should show count `7`, mean `84.29`, Emma `(98)`,
   the four above-mean names, and band counts `2, 3, 1, 1`.
5. Independently create one temporary out-of-range CSV outside the project
   fixtures, run the loader against it, and save the error. Do not add another
   permanent assignment file.

Retrieval check: explain why conversion and range validation belong in the
loader, why the rejected row must not update `count` or `total`, and why this
preserves the accumulator invariant. Reading and validating $n$ rows is
$O(n)$ time; the retained records use $O(n)$ space.

Submit the edited script, the invalid-score output, the valid report, the
out-of-range output, time spent, and help used. Stop after these checks; blank
names and missing headers can be reviewed next from actual evidence.

## Friday project application — December 18

No new implementation evidence appeared after Wednesday, so the same
validation boundary remains the only active milestone. Do not add pandas, SQL,
another script, or another numbered lesson. Treat `load_scores` as the
ingestion boundary of a small ML pipeline: downstream statistics are only
trustworthy if every accepted record satisfies the input contract.

Use one 90–120 minute block:

1. Run the unchanged program with `scores.csv` and preserve the complete first
   traceback. In one sentence, identify the rejected text and its CSV data-row
   number.
2. Add row-aware handling for a non-integer score. The `ValueError` must name
   the data row and rejected value, and the original conversion error must be
   preserved as its cause.
3. At the same loader boundary, reject scores below `0` or above `100` with a
   row-aware `ValueError`.
4. Rerun `scores.csv`, then run `scores_valid.csv` through `load_scores`,
   `report`, and `format_output`. Preserve both outputs. The valid report must
   still show count `7`, mean `84.29`, Emma `(98)`, the four above-mean names,
   and band counts `2, 3, 1, 1`.
5. Create a temporary out-of-range input outside the repository fixtures and
   preserve its complete error output. Then explain why the invalid record
   cannot update report state and how the same rule protects feature/target
   quality in the future diabetes regression pipeline.

This loader remains $O(n)$ time for $n$ rows, and retaining the validated
records remains $O(n)$ space. Submit the edited script, three captured runs,
the short invariant/ML explanation, time spent, and help used. If blocked,
stop after the first complete failure and submit that evidence; do not widen
the assignment. Blank-name and header diagnostics remain later review items.

## Monday focused support — December 21

The new `lesson_09_asgn.py` contains genuine progress: `load_data` opens the
CSV once, validates the schema and names, converts scores, rejects values
outside `0..100`, rejects empty data, and returns all seven records from
`scores_valid.csv`. Preserve that work. Do not implement `process_data` or
`report` today, and do not open another lesson.

Today's focused concept is **error provenance at an ingestion boundary**. A
validation error should identify the logical data record while retaining the
lower-level exception that explains the failed conversion. Complete one
60–90 minute milestone:

1. Move or carefully merge the improved loader into the canonical
   `lesson_09_score_pipeline.py`; do not leave two competing implementations.
2. Number CSV **data rows** from `1`, independently of physical file lines.
   Therefore `Gam,eight` is data row `8`, even though it is on physical line
   `9` after the header.
3. When integer conversion fails, raise the contextual `ValueError` using
   explicit exception chaining (`raise ... from ...`). The message must include
   data row `8` and the rejected text `eight`.
4. Run the canonical loader on `scores.csv` and preserve the complete
   traceback. Confirm that it shows both the original integer-conversion error
   and the contextual validation error.
5. Run the same canonical loader on `scores_valid.csv` and show that it returns
   seven aligned name/score records. Then exercise one temporary out-of-range
   input outside the repository fixtures and preserve that error.

Why this matters for ML: the contextual error locates the rejected observation,
while the chained cause distinguishes parsing failure from a later validation
rule. A rejected row must not be appended, so the retained records still satisfy
the loader contract. The scan remains `O(n)` time and the returned records use
`O(n)` space.

Submit the canonical edited script, the malformed traceback, the valid result,
the temporary out-of-range error, a two-sentence explanation of logical data
row versus physical line and exception chaining, time spent, and help used.
Stop there so this boundary can be reviewed before the reporting functions are
extended.

## Wednesday independent debugging — December 23

No new implementation or run evidence appeared after Monday, so do not extend
the report or begin another lesson. Work independently on the same ingestion
boundary for 60–90 minutes, using the code you already wrote in
`lesson_09_asgn.py` as evidence rather than starting over.

1. From memory, write two short predictions before running anything: which
   logical data row contains `eight`, and what two exception layers a chained
   traceback should show.
2. Consolidate the improved loading behavior into the canonical
   `lesson_09_score_pipeline.py`. Preserve its working report functions; do not
   implement the empty functions in the parallel assignment file.
3. Enumerate CSV data records from `1`, so the header is excluded and
   `Gam,eight` is data row `8`. On failed integer conversion, raise a contextual
   `ValueError` containing the row and rejected text, explicitly using
   `raise ... from ...` to retain the original conversion error.
4. Run the canonical program with `scores.csv` and save the complete
   traceback. Check it against both predictions from step 1. Stop and submit
   this first complete failure if the traceback is not yet correct.
5. After the malformed path is correct, run the same canonical pipeline with
   `scores_valid.csv`. Save the full report and verify count `7`, mean `84.29`,
   highest `Emma (98)`, above-mean names `Alice, Bob, Emma, Grace`, and bands
   `2, 3, 1, 1`.
6. Only if both paths pass, create one temporary out-of-range input outside the
   repository fixtures and confirm that its logical data row is reported. Do
   not add another permanent file.

Retrieval explanation: state why a rejected record must never be appended,
why logical data-row numbering is more useful to a data consumer than physical
line numbering here, and what information exception chaining preserves. The
loader remains an $O(n)$ scan and the returned validated records require
$O(n)$ space.

Submit the canonical edited script, malformed traceback, valid report, optional
out-of-range output if reached, your three-part explanation, time spent, and
help used. This is the evidence required before Lesson 14 can close.

## Submission checklist

- `lesson_09_score_pipeline.py`
- valid terminal output
- one malformed-input command and output
- `lesson-09-reflection.md` answering the four Lesson 9 prompts and noting
  whether the state-planning step helped

