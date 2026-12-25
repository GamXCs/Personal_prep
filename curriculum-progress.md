# AI/Data Science Grad School Prep Progress Log

## Learning direction confirmed November 12, 2026

The student confirms the current ML project is diabetes linear regression,
within the existing ten-project ML progression. Preserve that progression and
its order; do not replace it with a new project sequence. Retain the MLOps goals
and aim for internship readiness around Fall 2027, adjusting pace from evidence
rather than treating the target date as proof of mastery.

The local files reviewed on this date do not contain the ten-project list or
diabetes project implementation/status. Keep those details unspecified until
the existing plan and work are available; do not invent project names, completed
milestones, or mastery. The local pandas checkpoint and prior lesson records
remain historical evidence, not a reason to reset or displace the student's
confirmed current diabetes project. Reconcile any unfinished foundation work
as targeted support for that project rather than opening a competing backlog.

Use the six-phase approach in `advisor-instructions.md`: tool discovery;
repeated varied exercises; plain-English decomposition; independent tool
selection and coding; project application; and spaced review. Reduce hints
progressively, teach one unfamiliar layer at a time, and assess fresh attempts
rather than copied solutions. Record the plan, tool rationale, code/output,
help needed, and next review target alongside completion evidence.


Last updated: 2026-12-23

## Active lesson

**Lesson 14 — Designing Pipeline State Before Writing the Loop.** The student
confirmed this position on December 16, 2026. This supersedes the earlier Lesson
20 assignment and checkpoint entries, which are retained as historical records.
Use `lesson-14-pipeline-state-and-invariants.md` and inspect the existing
`lesson_09_score_pipeline.py` against its acceptance criteria before assigning
follow-up work or recording completion.

## Current module

- Foundation path — Python, NumPy, pandas, and SQL

## Schedule policy

- Monday: one focused concept, 60–90 minutes.
- Wednesday: independent practice, debugging, and review, 60–90 minutes.
- Friday: application to the ongoing project, 90–120 minutes.
- Each session should integrate pandas where it genuinely supports the same
  concept, while preserving core Python/NumPy understanding.
- Advance only after reviewing completed work. Unfinished work receives support
  and a narrower milestone, not another assignment.
- Use one monthly objective across a four-week cycle. Every fourth week is an
  independent checkpoint with limited scaffolding and no new major concept.
- Routine automation runs occur only Monday, Wednesday, and Friday. There are
  no overlapping project automations as of the September 7 reconciliation.

## Recorded local lesson state — through November 20, 2026

The November 12 student-confirmed direction above supersedes active-assignment
labels below. No completion or mastery is inferred from this reconciliation.

- **Most recently completed student lesson: Lesson 13 — Schema-Driven CSV
  Parsing and Residual Bias.** The student explicitly requested advancement on
  November 21 after the core implementation was reviewed and run successfully.
  `lesson_8_csv_code.py` now loads and validates header-named records, dispatches
  numeric conversion through a parser-function dictionary, preserves source
  records while adding prediction/residual/squared-error fields, and returns
  the expected aggregate results: count `8`, MSE `4.234375`, mean residual
  `-1.75`, within-five count `8`, and worst student `Ben`.
- Lesson 11's valid NumPy pipeline is complete by student-requested advancement
  on September 13. Its optional reflection and extra error-context write-up are
  recommended documentation rather than advancement blockers.
- The core `lesson_12_pandas_exam_report.py` submission was reviewed on
  September 27. It validates the schema and values, performs labeled column
  selection and row-wise means, retains complete rows through `idxmax` and a
  Boolean Series, assigns performance bands, and produces correct grouped
  counts and means. Historical files named
  Lessons 16–18 are reinforcement publications for Lesson 10, not evidence of
  separate completed student lessons. Lesson 19 is a companion publication for
  the Lesson 11 topic, not a later course position.
- Preserve those files as historical support material, but do not use their
  publication numbers to advance or calculate student progress.
- The student explicitly chose to defer presentation formatting, function
  decomposition, a saved malformed-input demonstration, and the written
  reflection. Treat these as optional cleanup rather than Lesson 12
  advancement blockers.
- The September 2026 independent checkpoint remains historical unfinished work,
  but the student explicitly chose advancement after completing the overlapping
  core-Python evaluation pipeline. Do not reopen it as a parallel assignment.
  Reuse any still-relevant pandas/SQL skills inside the current diabetes
  regression project rather than blocking the next lesson on the old artifact.
- Optional Lesson 11 cleanup: `rows_abv_85` is computed correctly, but the
  returned `"qualifying score rows"` field stores filtered student means rather
  than those 2-D rows; conversion errors also omit the rejected score text.
  These are useful documentation/contract improvements, not active blockers.

## Current monthly objective — September 2026

Build a reliable tabular-analysis pipeline that expresses the same dataset in
NumPy, pandas, and SQL-style operations, then connects the resulting feature
table to an AI-class evaluation question.

Cycle dates: Weeks 1–3 begin September 7, 14, and 21. The week beginning
September 28 is the independent checkpoint week.

Completion evidence:

- finish and review the Lesson 11 NumPy matrix pipeline;
- load and validate the same exam data with pandas;
- reproduce filtering and aggregation with pandas and SQL;
- explain rows, features, labels, grouping, and leakage in AI/database terms;
- complete an independent fourth-week mini-project with a fresh dataset and a
  short reflection comparing the three representations.

## Current monthly objective — November 23 to December 18, 2026

Build a reliable regression-evaluation table in pandas, connect its operations
to SQL, and transfer the workflow to the confirmed diabetes linear-regression
project when that project's actual files are locally available. Weeks beginning
November 23, November 30, and December 7 build the workflow. The week beginning
December 14 is an independent checkpoint with limited scaffolding and no new
major concept.

Evidence targets are vectorized prediction/error columns, complete-record
failure analysis, validation and structured summaries, an SQL-equivalent
explanation or query, and an independent evaluation artifact. Do not invent
the diabetes project's schema or create a replacement project while its
implementation is absent.

## Current status

- December 23 Wednesday practice review: no student edit, captured output,
  reflection, or commit appeared after Monday. Re-running both implementations
  confirms that `lesson_09_asgn.py` still identifies `Gam,eight` as physical
  row `9` and relies on implicit exception context, while the canonical
  `lesson_09_score_pipeline.py` still emits the raw conversion error. Both
  compile; the Lesson 14 example and completed Lesson 12 report run; pytest
  remains at the known baseline of five passes and seven historical failures
  in the retired Lesson 8 starter. Lesson 14 therefore remains the sole active
  work. Today's 60–90 minute independent debugging/retrieval block narrows the
  task to consolidating the already-written loader into the canonical script,
  numbering logical data rows from one, explicitly chaining the conversion
  cause, and capturing malformed plus valid runs. The temporary out-of-range
  case is attempted only after those two paths work. Reporting changes,
  pandas, SQL, the diabetes-project transfer, and a new monthly objective stay
  deferred until this evidence is reviewed.

- December 21 Monday submission review: commit `3ab07c3` adds
  `lesson_09_asgn.py`, whose `load_data` function is genuine partial Lesson 14
  evidence. It opens the file once, validates an exact `Name`/`Score` schema,
  checks missing and blank names, converts scores, rejects values outside
  `0..100`, rejects empty data, and returns the seven aligned records from
  `scores_valid.csv`. The file compiles, but running its committed main path on
  `scores.csv` reports physical line `9` rather than logical data row `8`, and
  the contextual conversion error has no explicit chained cause. The improved
  loader was also placed in a parallel `lesson_09_asgn.py` while the canonical
  `lesson_09_score_pipeline.py` remains unchanged and still emits the raw
  conversion traceback. Lesson 14 and the independent checkpoint therefore
  remain incomplete. Today's 60–90 minute focused support is only error
  provenance: consolidate the loader into the canonical script, number data
  rows from one, explicitly chain the integer-conversion cause, and preserve
  malformed, valid, and temporary out-of-range evidence. Defer `process_data`,
  reporting changes, pandas, SQL, and a new monthly objective until this work
  is reviewed. The repository baseline remains five passing tests and seven
  expected failures in the retired Lesson 8 starter.

- December 18 Friday application review: no student edit, saved output,
  reflection, or new commit appeared after Wednesday, so Lesson 14 remains
  incomplete and no advancement is justified. The existing pipeline still
  compiles; `scores.csv` still fails on data row 8 at the raw text `eight`,
  while the loader still lacks row-aware conversion errors and `0..100` range
  validation. The underlying report logic continues to produce the expected
  seven-record results with `scores_valid.csv`. Today's 90–120 minute project
  application stays at this single ingestion-contract boundary: preserve the
  initial traceback, add row-aware non-integer and range errors, rerun the
  malformed and valid paths, and exercise one temporary out-of-range case
  outside repository fixtures. Submit the edited script, three outputs, a
  brief accumulator-invariant/ML-data-quality explanation, time spent, and
  help used. This is the final independent-checkpoint session of the November
  23–December 18 cycle; review this evidence before closing the cycle or
  setting a new monthly objective. No pandas, SQL, diabetes schema, new file,
  or parallel assignment is opened. The unrelated pytest baseline remains
  five passes and seven expected failures in the retired Lesson 8 starter.

- December 16 Wednesday active-lesson review: the student-confirmed canonical
  position is Lesson 14, supported by the existing
  `lesson_09_score_pipeline.py`; the prior Lesson 20 cycle is historical and
  no longer active. The script has meaningful loader, report, and presentation
  boundaries and its report logic produces the expected seven-record results
  when given `scores_valid.csv`. Running it unchanged with the committed
  `scores.csv` stops at data row 8 (`Gam,eight`) with Python's raw integer
  conversion traceback. The loader does not yet add required row context and
  does not reject integer scores outside `0..100`, so Lesson 14 is not complete.
  Today's 60–90 minute independent debugging block stays inside the same script:
  preserve the first traceback, add row-aware non-integer and range errors,
  rerun the committed malformed path, run the valid path with
  `scores_valid.csv`, and exercise one temporary out-of-range case without
  changing project fixtures. Submit the edited script, all three outputs, time
  spent, and help used. No new lesson, pandas extension, SQL work, or parallel
  project artifact is opened. Next review must inspect this evidence before
  addressing any remaining acceptance criteria or recording completion.

- December 14 Monday independent-checkpoint review: no student-created
  `lesson_20_pandas_residual_report.py`, saved output, traceback, quiz response,
  new commit, or local diabetes-project implementation appeared after Friday.
  The Lesson 20 example and completed Lesson 12 report still compile and run.
  Pytest remains at 5 passes and 7 historical failures confined to the retired
  untouched Lesson 8 starter, so those failures are not advancement gates.
  Lesson 20 remains the sole active assignment. Because this is the fourth
  week of the November 23–December 18 cycle, today's 60–90 minute work is an
  independent checkpoint with no new major concept, starter, signatures, or
  tests. In the existing Lesson 20 script, independently load the supplied CSV,
  enforce exactly the four source labels regardless of order, report missing
  and unexpected labels separately, print the valid ordered labels and `(8,
  4)`, and demonstrate one in-memory missing-label case without editing the
  fixture. Submit the saved script, exact output or first complete traceback,
  diagnostic if reached, a brief set-versus-row-identity explanation, time
  spent, and help used. Numeric conversion, prediction, residuals, summaries,
  SQL, fitting, and a new artifact remain deferred. Next review must inspect
  this checkpoint evidence before ending the cycle or advancing.

- December 11 Friday application review: no student-created
  `lesson_20_pandas_residual_report.py`, saved output, traceback, quiz response,
  new commit, or local diabetes-project implementation appeared after
  Wednesday. The Lesson 20 example and completed Lesson 12 report still compile
  and run. Pytest remains at 5 passes and 7 historical failures confined to the
  retired untouched Lesson 8 starter, so those failures are not advancement
  gates. Lesson 20 remains the sole active assignment. Today's 90–120 minute
  project application narrows the work to one reviewable schema boundary in
  the existing script: independently load the supplied CSV, require exactly
  the four source labels, report missing and unexpected labels separately,
  print the valid ordered labels and `(8, 4)`, and exercise one temporary
  missing-label diagnostic without editing the fixture. Submit the nonempty
  saved script plus exact output or the first complete traceback, time spent,
  and help used. Set comparison is expected `O(c)` time and `O(c)` auxiliary
  space; loading is `O(n)` time and the table uses `O(n)` space. Numeric
  conversion, prediction, residuals, summaries, SQL, fitting, and a new
  artifact remain deferred. Next review must inspect this saved first-run
  evidence before advancement or the December checkpoint.

- December 9 Wednesday practice review: no student-created
  `lesson_20_pandas_residual_report.py`, saved output, traceback, quiz response,
  new commit, or local diabetes-project implementation appeared after Monday.
  The Lesson 20 example and completed Lesson 12 report still compile and run.
  Pytest remains at 5 passes and 7 historical failures confined to the retired
  untouched Lesson 8 starter, so those failures are not advancement gates.
  Lesson 20 remains the sole active assignment. Today's 60–90 minute
  independent debugging and retrieval block keeps Monday's schema boundary:
  predict the ordered labels and shape, independently load the supplied CSV,
  compare exact label sets, and report missing and unexpected labels
  separately on failure. From a main guard, print the valid ordered labels and
  `(8, 4)`, then perform one temporary missing-label diagnostic without editing
  the fixture. The minimum evidence is the saved script plus exact output or
  the first complete traceback. Set differences use expected `O(c)` time and
  `O(c)` auxiliary space; loading remains `O(n)` time and `O(n)` table space.
  Numeric conversion, prediction, residuals, summaries, SQL, fitting, and a new
  artifact remain deferred. Next review must inspect the saved script and
  first-run evidence before advancement.

- December 7 Monday support review: no student-created
  `lesson_20_pandas_residual_report.py`, saved output, traceback, quiz response,
  new commit, or local diabetes-project implementation appeared after Friday.
  The Lesson 20 example and completed Lesson 12 report still compile and run.
  Pytest remains at 5 passes and 7 historical failures confined to the retired
  untouched Lesson 8 starter, so those failures are not advancement gates.
  Lesson 20 remains the sole active assignment. Today's 60–90 minute focused
  concept is fail-fast schema validation: create the existing script, load the
  supplied CSV in one independently designed function, require exactly the four
  source labels by set comparison, and print ordered labels plus shape from a
  main guard. The minimum evidence is that saved script and exact output or the
  first complete traceback. Only after this passes may the student add an
  empty-table check. Numeric conversion, range validation, prediction,
  residuals, summaries, SQL, fitting, and a new artifact remain deferred.
  Label validation is `O(c)` expected time and `O(c)` auxiliary space for `c`
  columns; loading remains `O(n)` time and `O(n)` table space. Next review must
  inspect the saved script and its first-run evidence before advancement.

- December 4 Friday application review: no student-created
  `lesson_20_pandas_residual_report.py`, saved output, traceback, quiz response,
  new commit, or local diabetes-project implementation appeared after
  Wednesday. The Lesson 20 example and completed Lesson 12 report still run;
  relevant files compile. Pytest remains at 5 passes and 7 historical failures
  confined to the retired untouched Lesson 8 starter. Lesson 20 remains the
  sole active assignment. Today's 90–120 minute project slice is the observable
  evaluation-table boundary: create the existing script, implement one
  independently designed loader/validator for the supplied four-column CSV,
  and print shape, ordered labels, index, and dtypes from a main guard. Stop at
  and preserve the first complete failure. Only after that boundary passes may
  the student create an unassigned prediction Series, verify index equality,
  and check Amina `55.5`, Grace `71.25`, and Hugo `80.5`. This connects to the
  confirmed diabetes project through the general requirement that targets and
  predictions retain observation identity without inventing its absent schema.
  Loading/validation is `O(n)` time and the fixed-width table is `O(n)` space.
  Residuals, summaries, SQL, fitting, and new artifacts remain deferred. Next
  review must inspect the saved script and exact output or traceback.

- December 2 Wednesday practice review: no student-created
  `lesson_20_pandas_residual_report.py`, saved output, traceback, quiz response,
  new commit, or local diabetes-project implementation appeared after Monday.
  The Lesson 20 example and completed Lesson 12 report still run. The baseline
  remains 5 passing and 7 failing tests; the failures are confined to the
  retired untouched Lesson 8 starter and are not advancement gates. Lesson 20
  remains the sole active assignment. Today's 60–90 minute independent
  debugging block has one required checkpoint: create the existing script,
  load `lesson-08-student-data.csv`, require exactly the four source labels
  regardless of order, visibly convert the three numeric columns, and print
  shape, ordered labels, index, and dtypes. Predict those observations before
  running, then stop at the first mismatch and submit the saved script plus its
  last correct output or complete traceback. Only if this passes, create an
  unassigned vectorized prediction Series, verify its index against the table,
  and check Amina `55.5`, Grace `71.25`, and Hugo `80.5`. Residuals, summaries,
  SQL, fitting, and a new lesson remain deferred. Loading and conversion are
  `O(n)` time and the fixed-width table is `O(n)` space. Next review must
  inspect the saved script and output/failure before advancement.

- November 30 Monday support review: no new commit,
  `lesson_20_pandas_residual_report.py`, saved output, traceback, quiz response,
  or local diabetes-project implementation appeared after Friday. The separate
  Lesson 20 example and completed Lesson 12 report still run successfully. The
  test baseline remains 5 passes and 7 failures, all seven in the retired
  untouched Lesson 8 starter and not advancement gates. Lesson 20 remains the
  sole active assignment; Lesson 21, SQL, model fitting, and a parallel project
  artifact remain closed. Today's focused 60–90 minute support concept is an
  observable pandas table contract: create the existing Lesson 20 script with
  a main guard and one loading/validation function, read the supplied CSV,
  require the four source labels, convert numeric fields visibly, and print
  shape, ordered labels, and index. The minimum evidence is that saved script
  through the metadata output or its first complete traceback. Only after that
  boundary is correct may the student compute an unassigned vectorized
  prediction Series and verify its index plus Amina `55.5`, Grace `71.25`, and
  Hugo `80.5`. Residuals and summaries remain deferred until actual work can be
  reviewed. Loading/validation is `O(n)` time and the fixed-width table uses
  `O(n)` space. Next review must inspect the saved script and output/failure
  before advancement.

- November 27 Friday application review: no new commit,
  `lesson_20_pandas_residual_report.py`, saved output, traceback, quiz response,
  or local diabetes-project implementation appeared after Wednesday. The
  separate Lesson 20 vectorization example and completed Lesson 12 pandas
  report both run successfully. The test baseline remains 5 passes and 7
  failures, all seven in the retired untouched Lesson 8 starter and not
  advancement gates. Lesson 20 remains the sole active assignment. Today's
  90–120 minute project-style vertical slice uses the same script and supplied
  hand-checkable regression table: document input/output/derived columns and
  the row-identity invariant; load and inspect shape, labels, and index; assign
  vectorized prediction, residual, and squared-error columns while checking
  alignment after each boundary; print all eight complete rows; then, only if
  correct, return the structured summary and complete worst-error row. The
  acceptance oracles remain count `8`, MSE `4.234375`, mean residual `-1.75`,
  within-five count `8`, and worst row Ben. Add only generic transfer notes
  about prediction input, observation-aligned residuals, and failure analysis;
  do not invent the absent diabetes schema, split, features, or results. The
  minimum evidence is the saved script through loading plus its last correct
  output or first complete failure. SQL, fitting, splitting, grouping, a new
  lesson, and a parallel artifact remain deferred. Next review must inspect
  that actual script and evidence before advancement.

- November 25 Wednesday practice review: no new commit,
  `lesson_20_pandas_residual_report.py`, saved output, traceback, quiz response,
  or local diabetes-project implementation appeared after Monday. The separate
  Lesson 20 example and completed Lesson 12 report both compile and run. The
  test baseline remains 5 passes and 7 failures, all seven in the retired
  untouched Lesson 8 starter and not advancement gates. Lesson 20 therefore
  remains the sole active assignment; no SQL extension, new numbered lesson,
  or project schema is opened. Today's 60–90 minute independent practice uses
  three checkpoints in the same Lesson 20 script: (1) load and validate the
  source table, then print its shape, ordered labels, and index; (2) compute
  only the vectorized `prediction` Series, then inspect its length/index and
  the known Amina/Grace/Hugo values; (3) assign that Series and compute
  `residual` and `squared_error`, checking after each assignment that row count,
  order, and index remain unchanged. Predict each checkpoint result before
  running, save after each boundary, and stop at the first mismatch. The
  minimum review evidence is the saved script through checkpoint 1 plus its
  last correct output or first complete failure. Summary statistics and the
  worst complete row are attempted only after all three derived columns align.
  Retrieval review asks why equal lengths alone do not prove alignment, what a
  negative residual means, and why SQL computed expressions preserve one
  result per selected row. Each column operation is `O(n)` time and its stored
  Series uses `O(n)` space. Next review must inspect the actual script and its
  output/failure before advancement.

- November 23 Monday advancement review: commit `03a5621` is genuine Lesson 13
  completion evidence. `lesson_8_csv_code.py` compiles, and its loader,
  copy-before-transform evaluator, and one-pass summary independently reproduce
  count `8`, MSE `4.234375`, mean residual `-1.75`, within-five count `8`, and
  worst student `Ben`. The completed Lesson 12 report also compiles and runs.
  The test baseline remains 5 passes and 7 failures, all seven in the explicitly
  retired untouched Lesson 8 starter and not advancement gates. The historical
  September checkpoint is closed by explicit advancement, and no local
  diabetes-project implementation/schema exists. Advancement is justified.
  Lesson 20 is the canonical first lesson after Lesson 13; number 20 preserves
  historical Lessons 14–19 and does not imply six later completions. Today's
  60–90 minute concept is pandas index-aligned vectorized prediction, residual,
  and squared-error columns using verified Lesson 13 data/formula. Submit
  `lesson_20_pandas_residual_report.py` plus valid output or the first complete
  failure. No row-wise loop/`apply`, fitting, splitting, grouping, scikit-learn,
  or invented diabetes schema is part of today's work.

- November 21 student-requested Lesson 13 completion: reviewed and executed the
  core loader, evaluator, and one-pass summary in `lesson_8_csv_code.py`. The
  verified summary matches every numeric oracle: count `8`, MSE `4.234375`,
  mean residual `-1.75`, within-five count `8`, and worst student `Ben`.
  Decimal parsing, exact schema checking, row validation, finite/range checks,
  copy-before-transform behavior, complete-record alignment, and the linear
  maximum scan are present. At the student's explicit request, the separate
  presentation function, saved malformed run, and reflection are accepted as
  deferred documentation/presentation work rather than advancement blockers.
  Mark Lesson 13 complete. Do not reopen the September checkpoint as a competing
  backlog; choose the next focused lesson from fresh evidence and connect it to
  the confirmed diabetes regression project.

- November 20 Friday checkpoint/project review: Thursday edits to
  `lesson_8_csv_code.py` are genuine student work. The file now has a runnable
  CSV loader, an `evaluate_data` transformation that copies each record before
  adding prediction fields, and the beginning of a one-pass aggregate scan.
  Preserve that work, but do not make its unfinished `student_math_figures`
  function a parallel assignment: the module currently loads data and exits
  without presenting a report. No `september_checkpoint_model_report.py`,
  checkpoint output, traceback, reflection, or local diabetes-project
  implementation is present. The completed Lesson 12 pandas report still
  compiles and runs with the expected grouped summary. The full test baseline
  remains 5 passes and 7 failures, all from the retired Lesson 8 starter and
  not advancement gates. The unnumbered September checkpoint remains the sole
  active artifact; Lesson 13, SQL, and a new monthly cycle remain closed.
  Today's 90–120 minute Friday application transfers the student's newly used
  load→transform→inspect pattern into pandas: create and save only
  `september_checkpoint_model_report.py`; load the supplied checkpoint CSV;
  print type, `(12, 5)` shape, and ordered labels; add vectorized
  `AbsoluteError`; then select and print the complete `r06` row with
  `Actual = 94`, `Predicted = 84`, and `AbsoluteError = 10`. Run and save after
  each boundary. A partial script plus the last correct output or first complete
  failure is sufficient review evidence. Only after the row works, add three
  short comments mapping the operations to the diabetes regression project in
  generic terms: prediction table input, per-row error derivation, and one
  observation retained for failure analysis. Do not invent the absent project
  schema. The retrieval check asks why copying dictionaries in the historical
  core-Python transformation and assigning a new pandas column both protect
  source observations, and why a whole-row filter preserves model/split
  identity. Loading, vectorized derivation, and selection are each `O(n)` time;
  the error column and Boolean mask each require `O(n)` additional storage.
  Grouping, `idxmax`, threshold filtering, extra validation, SQL, and finishing
  the historical Lesson 8 report remain deferred.

- November 18 Wednesday checkpoint practice review: no new commit, checkpoint
  script, partial output, traceback, reflection, or local diabetes-project
  implementation appeared after Monday. The completed Lesson 12 pandas report
  still compiles and runs with the expected grouped summary. The full test run
  remains at 5 passes and 7 failures, all from the retired unfinished Lesson 8
  starter and therefore not advancement gates. The unnumbered September
  checkpoint remains the sole active artifact; Lesson 13, SQL, and a new
  monthly cycle remain closed. Today's 60–90 minute independent practice is a
  three-checkpoint debugging trace in one saved
  `september_checkpoint_model_report.py`: (1) load the supplied CSV and print
  type, shape, and ordered labels; (2) create the `RunID == "r06"` Boolean mask
  and print its type, shape, true-count, and matching index; (3) apply that mask
  to the whole DataFrame and print the complete row. Predict each result before
  running and save after every checkpoint. The minimum evidence is the script
  through checkpoint 1 plus its output, or the first complete traceback; stop
  at the first mismatch instead of adding features. Only if the complete row
  correctly contains `Actual = 94` and `Predicted = 84` may the student add a
  vectorized `AbsoluteError` column and confirm `10`. Retrieval review asks why
  the mask has one Boolean per input row, why applying it once preserves row
  identity, and how the same predicate corresponds to SQL `WHERE`. For `n`
  rows, building and applying the mask are `O(n)` time and the mask uses
  `O(n)` auxiliary space. This is Wednesday debugging and retrieval inside the
  existing checkpoint, not a new lesson or parallel backlog.

- November 16 Monday checkpoint support review: no new commit, checkpoint
  script, partial output, traceback, reflection, or local diabetes-project
  implementation appeared after Friday. The completed Lesson 12 pandas report
  still runs and produces the expected grouped summary. The full test run is
  unchanged at 5 passes and 7 failures; all seven failures come from the
  explicitly retired unfinished Lesson 8 starter and are not advancement
  gates. The unnumbered September checkpoint therefore remains the sole active
  artifact; Lesson 13, SQL, and a new monthly cycle remain closed. Today's
  focused 60–90 minute concept is **Boolean selection preserves a complete
  observation for error analysis**. In one saved
  `september_checkpoint_model_report.py`, load the supplied CSV, print its
  shape and ordered labels, select the complete row where `RunID == "r06"`,
  and print that row. Confirm `Actual = 94` and `Predicted = 84`. Only after
  this works, create vectorized `AbsoluteError` and confirm `10`. Run and save
  after the load and after the selection. The minimum evidence is the partial
  program plus correct one-row output or the first complete failure. Retrieval
  review asks the student to predict and then inspect the selection's type and
  shape and explain why applying one mask to the whole DataFrame preserves row
  identity. For `n` rows, the Boolean scan is `O(n)` time and its mask is
  `O(n)` space; it parallels SQL `WHERE RunID = 'r06'` and supports inspecting
  one regression prediction without inventing the absent diabetes-project
  schema. Grouping, `idxmax`, threshold filtering, schema rejection, SQL, and
  historical Lesson 8 repair remain deferred.

- November 13 Friday checkpoint/project review: no commit, checkpoint script,
  partial implementation, saved output, traceback, or diabetes-project file
  appeared after Wednesday's run. The November 12 direction confirms diabetes
  linear regression as the ongoing ML project, but the repository still has no
  implementation or status evidence for that project; do not invent its data
  contract or open a second artifact. The unnumbered September checkpoint
  remains the sole active work and serves as targeted evaluation-table support
  for the confirmed project. Lesson 13, SQL, and a new monthly cycle remain
  closed. Today's 90–120 minute Friday block has one required artifact:
  `september_checkpoint_model_report.py`. First save a program that loads
  `september-checkpoint-model-results.csv` and prints the DataFrame type, shape,
  and ordered labels; run it and confirm `(12, 5)`. Then filter the whole table
  for `RunID == "r06"` and print the complete source row, confirming `Actual =
  94` and `Predicted = 84`. Only after that succeeds, add vectorized
  `AbsoluteError` and confirm `r06 = 10`. Save and run after each step. A saved
  partial script plus the first complete traceback or incorrect output is valid
  review evidence. If the one-row result works, use the remaining time to write
  two sentences explaining how this same load/derive/select pattern would help
  inspect an individual prediction in a regression evaluation table; do not
  claim or implement a diabetes-project schema. Grouping, `idxmax`, threshold
  filtering, schema rejection, SQL, and historical Lesson 8 repair remain
  deferred. Loading and Boolean selection are each `O(n)` time; the mask uses
  `O(n)` auxiliary space. This is Friday application inside the existing
  checkpoint, not a new lesson or parallel backlog.

- November 11 Wednesday checkpoint practice review: commit `f879c96` from
  November 10 is genuine new work, but it does not contain the active
  `september_checkpoint_model_report.py`, checkpoint output, or checkpoint
  traceback. The commit instead revises the historical Lesson 8 submission.
  The new `parse_numeric_fields` and `load_students` code shows useful schema,
  conversion, range, blank-name, extra-cell, and empty-data validation work.
  However, `python3 lesson_8_csv_code.py` currently stops at the first module-
  level report print with `NameError: name 'worst_student_name' is not
  defined`: the older prediction/report block is indented after
  `return student_lst` and cannot run, and the `__main__` block assigns a path
  without calling the loader. Preserve this work; its repair is not a second
  active assignment. The retired Lesson 8 starter tests also remain unrelated
  to the canonical checkpoint and their seven failures are not advancement
  gates. `lesson_12_pandas_exam_report.py` still compiles and runs, producing
  the expected grouped pandas summary, so the smallest checkpoint transfer is
  appropriately calibrated. The unnumbered September checkpoint remains the
  sole active work; Lesson 13, SQL, and a new monthly cycle remain closed.
  Today's 60–90 minute independent practice has one required artifact:
  create `september_checkpoint_model_report.py`, load the supplied checkpoint
  CSV, print its type, `(12, 5)` shape, and ordered labels, then select and
  print the complete `r06` source row. Only after that works, assign vectorized
  `AbsoluteError` and confirm `r06 = 10`. Run after each operation. Submit the
  saved script plus working output, or stop at and preserve the first complete
  traceback/incorrect output. Do not edit `lesson_8_csv_code.py`, add grouping,
  use `idxmax`, filter thresholds, add SQL, or begin another lesson today.
  Retrieval review: explain why code after a function's `return` is
  unreachable, and why a Boolean mask applied to the whole DataFrame preserves
  the identity and fields of `r06`. The load is `O(n)` time; the mask scan is
  `O(n)` time and uses `O(n)` Boolean space.

- November 9 Monday checkpoint support review: no checkpoint implementation,
  partial file, traceback, saved output, reflection, or new Git commit appeared
  after Friday. The unnumbered September checkpoint remains the sole active
  work; Lesson 13, SQL, and a new monthly cycle remain closed. Today's focused
  60–90 minute concept is **make the data-loading boundary observable before
  transforming data**. Create `september_checkpoint_model_report.py`, load
  `september-checkpoint-model-results.csv`, and print the DataFrame type, shape,
  ordered column labels, and the complete source row whose `RunID` is `r06`.
  Confirm shape `(12, 5)` and source values `Actual = 94` and
  `Predicted = 84`. Run and save immediately after the load and again after the
  row selection. The minimum review evidence is the partial program plus this
  inspection output or the first complete traceback/incorrect output. Only if
  that boundary works, add one vectorized `AbsoluteError` column and confirm
  `r06 = 10`. The 12-row report, schema rejection, grouping, `idxmax`, threshold
  filtering, further validation, reflection, and SQL remain deferred. This is
  targeted support inside the existing checkpoint, not a new lesson or
  parallel backlog.

- November 6 Friday checkpoint project review: no checkpoint implementation,
  partial file, traceback, saved output, reflection, or new Git commit appeared
  after Wednesday. The unnumbered September checkpoint remains the sole active
  work; Lesson 13, SQL, and a new monthly cycle remain closed. Today's 90–120
  minute project block has one required artifact:
  `september_checkpoint_model_report.py`. First reproduce Wednesday's smallest
  read-transform-select pipeline: load the supplied CSV, assign vectorized
  `AbsoluteError`, select the complete `r06` row by `RunID`, and print only
  `RunID`, `Actual`, `Predicted`, and `AbsoluteError`. Confirm values `94`,
  `84`, and `10`, running and saving after each operation. If blocked, preserve
  the partial file and the first complete traceback or incorrect output; that
  is sufficient review evidence. Only if the one-row result works, extend the
  same artifact to print the complete 12-row identity/error table and confirm
  `r01 = 4` and `r12 = 5`. Ordered-schema validation, grouping, `idxmax`,
  threshold filtering, further validation, reflection, and SQL remain deferred.
  This is Friday application work inside the existing checkpoint, not a new
  lesson or parallel backlog.

- November 4 Wednesday checkpoint practice review: no checkpoint
  implementation, partial file, traceback, saved output, reflection, or new Git
  commit appeared after Monday. The unnumbered September checkpoint remains the
  sole active work; Lesson 13, SQL, and a new monthly cycle remain closed.
  Today's 60–90 minute independent practice repeats Monday's smallest runnable
  pipeline, with retrieval and debugging gates: before coding, write the four
  expected values for `r06` (`Actual = 94`, `Predicted = 84`,
  `AbsoluteError = 10`); then create
  `september_checkpoint_model_report.py`, load the supplied CSV, assign a
  vectorized `AbsoluteError` column, select the complete `r06` row by its
  `RunID`, and print only `RunID`, `Actual`, `Predicted`, and `AbsoluteError`.
  After each operation, run the file and inspect the object type or shape. If
  blocked, stop at the first failure and preserve the partial file plus the
  complete traceback or incorrect output. That debugging evidence is a valid
  submission. The other rows, ordered-schema check, grouping, `idxmax`,
  threshold filtering, additional validation, reflection, and SQL remain
  deferred. This is retrieval and debugging inside the existing checkpoint,
  not a new lesson or parallel assignment.

- November 2 Monday checkpoint support review: no checkpoint implementation,
  partial file, traceback, saved output, reflection, or new Git commit appeared
  after Friday. The unnumbered September checkpoint remains the sole active
  work; Lesson 13, SQL, and a new monthly cycle remain closed. Today's focused
  60–90 minute concept is a **runnable read-transform-select pipeline**: create
  `september_checkpoint_model_report.py`, load the supplied CSV, derive the
  vectorized `AbsoluteError` column, select the complete `r06` row, and print
  `RunID`, `Actual`, `Predicted`, and `AbsoluteError`. The expected error is
  `10`. Save and run after each of those three operations. The minimum review
  evidence is the partial program plus its one-row output or the first complete
  traceback/incorrect output. The other rows, ordered-schema check, grouping,
  `idxmax`, threshold filtering, additional validation, reflection, and SQL
  remain deferred. This is a smaller milestone inside the existing checkpoint,
  not a new numbered lesson or parallel backlog.

- October 30 Friday checkpoint project review: no checkpoint implementation,
  partial file, traceback, saved output, reflection, or new Git commit appeared
  after Wednesday. The unnumbered September checkpoint remains the sole active
  work; Lesson 13, SQL, and the October cycle remain closed. Today's 90–120
  minute project block keeps one reviewable artifact:
  `september_checkpoint_model_report.py`. First reproduce Wednesday's three-row
  result for `r01`, `r06`, and `r12` with vectorized `AbsoluteError` values 4,
  10, and 5. Save and run that result before extending it. Only if it works,
  add the exact ordered-schema check and print the full 12-row
  `RunID`/`Actual`/`Predicted`/`AbsoluteError` table. If blocked, preserve the
  partial file and first complete traceback or incorrect output. Grouping,
  `idxmax`, threshold filtering, additional validation, reflection, and SQL
  remain deferred. This is Friday application work inside the existing
  checkpoint, not a new lesson or parallel backlog.

- October 28 Wednesday checkpoint practice review: no checkpoint
  implementation, partial file, traceback, saved output, reflection, or new
  Git commit appeared after Monday. The unnumbered September checkpoint remains
  the sole active work; Lesson 13, SQL, and the October cycle remain closed.
  Today's 60–90 minute independent practice is one smallest runnable slice in
  `september_checkpoint_model_report.py`: load the supplied CSV, create the
  vectorized absolute-error Series, assign it as `AbsoluteError`, and print
  only the `r01`, `r06`, and `r12` rows with `RunID`, `Actual`, `Predicted`,
  and `AbsoluteError`. The expected errors are 4, 10, and 5. Run and save after
  each operation; if blocked, preserve the partial file and the first complete
  traceback or incorrect output. The full 12-row display, ordered-schema check,
  grouping, `idxmax`, filtering, further validation, reflection, and SQL remain
  deferred. This is retrieval and debugging inside the existing checkpoint,
  not a new lesson or parallel assignment.

- October 26 Monday checkpoint support review: no checkpoint implementation,
  partial file, traceback, saved output, reflection, or new Git commit appeared
  after Friday. The unnumbered September checkpoint remains the sole active
  work; Lesson 13, SQL, and the October cycle remain closed. Today's 60–90
  minute focused concept is **derived-column data lineage**: one labeled
  `AbsoluteError` value must remain attached to the same source row throughout
  a pandas transformation. Work in three saved checkpoints in
  `september_checkpoint_model_report.py`: (1) load the CSV and print shape and
  ordered columns, (2) create the vectorized error Series and print its index
  plus the DataFrame index, and (3) assign it and print the 12 complete
  `RunID`/`Actual`/`Predicted`/`AbsoluteError` rows. Confirm `r01 = 4`,
  `r06 = 10`, and `r12 = 5`. The minimum review evidence is the partial file
  plus the output from the last working checkpoint or the first complete
  traceback. Grouping, `idxmax`, filtering, additional validation, reflection,
  and SQL remain deferred. This is targeted support inside the existing
  checkpoint, not a new lesson or parallel assignment.

- October 23 Friday checkpoint project review: no checkpoint implementation,
  partial file, traceback, saved output, or reflection appeared after
  Wednesday. The unnumbered September checkpoint remains the sole active work;
  Lesson 13, SQL, and the October cycle remain closed. Today's 90–120 minute
  application block has one required artifact:
  `september_checkpoint_model_report.py` containing the valid-data path from
  CSV load through exact ordered-schema checking and a vectorized
  `AbsoluteError` column. Print the 12-row
  `RunID`/`Actual`/`Predicted`/`AbsoluteError` table and confirm `r01 = 4`,
  `r06 = 10`, and `r12 = 5`. Work in short run-and-save cycles; if blocked,
  preserve the partial file and the first complete traceback or incorrect
  output. Only after this evidence works, add the existing two-key
  `Model`/`Split` count-and-mean summary. `idxmax`, threshold filtering,
  further validation, reflection, and SQL remain deferred; this is a narrower
  project milestone inside the same checkpoint, not a new assignment.

- October 21 Wednesday checkpoint practice review: no checkpoint
  implementation, partial file, traceback, saved output, or reflection appeared
  after Monday. The unnumbered September checkpoint remains the sole active
  work; Lesson 13, SQL, and the October cycle remain closed. Today's 60–90
  minute independent practice keeps Monday's exact vertical slice: retrieve
  the expected errors for `r01`, `r06`, and `r12` before running code; load the
  CSV; require the exact ordered schema; create vectorized `AbsoluteError`;
  and print the 12-row `RunID`/`Actual`/`Predicted`/`AbsoluteError` table. Then
  verify that the derived Series has the same index as the source table and
  that `r06` has error 10. Run after each operation and debug only the first
  failure. The minimum review evidence is the partial `.py` file plus correct
  output or the first complete traceback. Grouping, `idxmax`, filtering,
  further validation, reflection, and SQL remain deferred; this is practice
  inside the existing checkpoint, not another assignment.

- October 19 Monday checkpoint support review: no checkpoint implementation,
  partial file, traceback, saved output, or reflection appeared after Friday.
  The unnumbered September checkpoint remains the sole active work; Lesson 13,
  SQL, and the October cycle remain closed. Today's 60–90 minute focused
  concept is **aligned Series arithmetic creates a row-preserving derived
  column**. In `september_checkpoint_model_report.py`, load the supplied CSV,
  verify only the exact ordered schema, create `AbsoluteError` from `Actual`
  and `Predicted` with vectorized subtraction, `.abs()`, and assignment, then
  print `RunID`, `Actual`, `Predicted`, and `AbsoluteError`. Check 12 rows and
  `r06` error 10. The minimum review evidence is the partial `.py` file plus
  correct output or the first complete traceback. Grouping, `idxmax`, threshold
  filtering, further validation, reflection, and SQL remain deferred. This is
  a smaller vertical slice inside the existing checkpoint, not a new lesson.

- October 16 Friday checkpoint support review: no checkpoint implementation,
  partial file, traceback, saved output, or reflection appeared after Monday.
  The unnumbered September checkpoint remains the sole active work; Lesson 13,
  SQL, and the October cycle remain closed. Today's 90–120 minute project block
  narrows the minimum evidence further to a **load-and-error table** in
  `september_checkpoint_model_report.py`: load the supplied CSV, reject an
  incorrect ordered schema, create vectorized `AbsoluteError`, and print only
  `RunID`, `Model`, `Split`, and `AbsoluteError`. Confirm that the output has 12
  rows and that `r06` has error 10. If this works, add the existing two-key
  `Model`/`Split` count-and-mean summary; if it fails, preserve the partial file
  and complete first traceback. `idxmax`, threshold filtering, further
  validation, reflection, and SQL remain deferred. This is a smaller vertical
  slice inside the same independent checkpoint, not a new lesson or backlog.

- October 12 Monday checkpoint support review: no checkpoint implementation,
  partial file, traceback, saved output, or reflection appeared after Friday.
  The unnumbered September checkpoint remains the sole active work; Lesson 13,
  SQL, and the October cycle remain closed. Today's 60–90 minute focused
  concept is **reading the structure of a two-key pandas `groupby` result**.
  Create `september_checkpoint_model_report.py` and stop after a reviewable
  vertical slice: load the supplied CSV, require the exact ordered schema,
  create vectorized `AbsoluteError`, and print the grouped count and mean for
  `Model` and `Split`. Before comparing values, inspect the result's type,
  shape, column labels, and index names; explain in one or two sentences why
  the output has four groups. The minimum evidence is the partial `.py` file
  plus either its output or the first complete traceback. Complete-row
  `idxmax`, threshold filtering, additional validation, reflection, and SQL
  remain deferred until this slice is reviewed. This is targeted support
  inside the existing checkpoint, not a new assignment or major concept.

- October 9 Friday checkpoint review: no checkpoint implementation, partial
  file, traceback, saved output, or reflection appeared after Wednesday. The
  unnumbered September checkpoint remains the sole active work; Lesson 13, SQL,
  and the October cycle remain closed. Today's 90–120 minute project block has
  one required deliverable: create and run
  `september_checkpoint_model_report.py` through the exact ordered-schema
  check, vectorized `AbsoluteError`, and the four `Model`/`Split` count-and-mean
  results. Use the expected facts already printed in the checkpoint brief as a
  retrieval oracle, and run after each operation. If the grouped report works,
  add complete-row `idxmax` recovery and the validation threshold mask; if it
  does not, preserve the first complete traceback or incorrect output. Further
  validation, malformed-input evidence, reflection, and SQLite remain deferred
  so this session does not create another backlog.

- October 7 Wednesday checkpoint review: no checkpoint program, partial code,
  traceback, saved output, or reflection appeared after Monday, so advancement
  is still unsupported. The September independent checkpoint remains the sole
  active work; no Lesson 13, SQL extension, or October objective was opened.
  Today's 60–90 minute independent practice is limited to one runnable pandas
  slice in `september_checkpoint_model_report.py`: load the supplied CSV,
  assert the exact ordered schema, create vectorized `AbsoluteError`, and print
  the two-key `Model`/`Split` count-and-mean summary. Before coding, write the
  four expected group results from the checkpoint brief; after each operation,
  inspect its type, shape, or index and compare the final values. If blocked,
  stop at the first failure and preserve the file plus the complete traceback
  or incorrect output. `idxmax`, threshold filtering, additional validation,
  reflection, and SQL remain conditional on this minimum report working.

- October 5 Monday checkpoint recovery review: no checkpoint program, partial
  implementation, traceback, saved output, malformed-data evidence, or
  reflection has appeared since Friday. The September independent checkpoint
  therefore remains the sole active work, and the October cycle and Lesson 13
  remain closed. Today's focused 60–90 minute concept is **preserving table
  semantics through labeled vectorized operations**. Build only a thin valid
  path in `september_checkpoint_model_report.py`: load the supplied CSV,
  confirm the exact ordered columns, create `AbsoluteError` from the labeled
  `Actual` and `Predicted` Series, and group by both `Model` and `Split` to
  obtain count and mean error. Stop and save the first traceback or incorrect
  output if those four grouped results do not match the supplied facts. Only
  after they match, use `idxmax` to retain the complete `r06` row and one
  Boolean mask to retain complete validation rows `r02`, `r03`, and `r08`.
  Remaining validation rules, malformed-input evidence, reflection, and SQL
  stay deferred. This is a narrower milestone within the existing checkpoint,
  not a new assignment.

- October 2 Friday checkpoint review: no student checkpoint program,
  reflection, saved output, or malformed-data evidence has appeared, so the
  September independent checkpoint remains the sole active work and the
  October cycle does not begin yet. Friday's 90–120 minute project session is
  a bounded pandas completion block, not the previously planned SQLite
  extension. Create `september_checkpoint_model_report.py`, first producing the
  valid report through ordered-schema validation, vectorized
  `AbsoluteError`, the two-key `Model`/`Split` summary, complete worst-row
  recovery, and complete validation-row filtering. Run and compare each stage
  with the supplied expected facts. Only after the valid report works, add the
  remaining input checks, preserve one deliberate malformed-input rejection,
  and answer the four retrieval questions in
  `september-checkpoint-reflection.md`. Save the current code and first failing
  output if the report is not complete by the end of the session. SQLite stays
  deferred until this evidence is reviewed; no Lesson 13 or parallel task was
  opened.

- September 30 Wednesday checkpoint review: no student checkpoint program or
  reflection has appeared since Monday, so the September independent
  checkpoint remains the sole active work and Lesson 13 stays closed. The
  supplied dataset was rechecked independently: it has shape `(12, 5)`, every
  `Model`/`Split` group contains three rows, the validation MAEs are `6.0` and
  `3.0`, the test MAEs are `6.0` and `5.0`, `r06` is the complete worst-error
  row, and `r02`, `r03`, and `r08` meet the validation threshold. Today's
  60–90 minute independent milestone is a runnable valid-data path in
  `september_checkpoint_model_report.py`: load the table, verify the exact
  ordered schema, add vectorized `AbsoluteError`, print the two-key summary,
  recover the complete `idxmax` row, and filter the complete validation rows.
  Run after each stage and debug the first failing operation. If that path
  works, add input validation and one deliberate malformed-input run; otherwise
  stop at the first correct end-to-end report and bring the traceback or output
  for review. Do not start Friday's SQLite work early.

- September 28 Monday checkpoint launch: reviewed the committed Lesson 12
  submission and confirmed its core pandas operations run with the expected
  grouped counts and means. Opened the required fourth-week independent
  checkpoint rather than a new numbered lesson. The fresh 12-row model-results
  dataset and limited-scaffolding brief ask for schema/value validation,
  vectorized absolute error, a two-key `Model`/`Split` summary, direct recovery
  of the complete worst-error row, and a complete-row validation filter. The
  60–90 minute Monday target is the pandas result only. Wednesday will review
  and debug the same artifact; Friday will add the SQL representation and short
  comparison reflection. Advancement is blocked until checkpoint evidence is
  reviewed.

- September 27 student-led completion review: ran and inspected
  `lesson_12_pandas_exam_report.py`. The program compiles and its pandas logic
  is correct: exact-schema and value validation, explicit exam-column
  selection, row-wise `StudentMean`, Sarah's complete `idxmax` row, complete
  Alice/Sarah/Emma filtering, ordered performance-band assignment, and the
  expected grouped result (`Developing: 2, 78.0`; `Excellent: 2, 94.0`;
  `Strong: 1, 89.5`). The student requested that report formatting, function
  boundaries, malformed-run documentation, and reflection be skipped for now
  because those are not current learning priorities. Accepted the core pandas
  evidence as Lesson 12 completion and recorded the remaining items as
  optional cleanup. No new lesson was published on Sunday. The next scheduled
  run should use the September 28 checkpoint-week rules and review this evidence
  before assigning any fresh work.

- September 25 Friday review: no Lesson 12 implementation or reflection is
  present, so there is still no evidence supporting advancement. The Lesson 12
  lesson file was modified after the September 23 review; that curriculum
  material is preserved, but it is not a student submission. The independent
  pandas example and completed Lesson 11 report compile, and the pandas example
  runs with the expected complete-row filter and grouped means. Lesson 12
  remains the sole active assignment. Use today's 90–120 minute project session
  to finish one end-to-end valid-data report in
  `lesson_12_pandas_exam_report.py`: load and validate the exact schema, inspect
  shape/columns/dtypes, explicitly select `Exam1` and `Exam2`, derive
  `StudentMean`, recover Sarah's complete row with `idxmax`, filter the complete
  Alice/Sarah/Emma rows, assign the three performance bands, and produce the
  count/mean grouped summary. Run after each stage and save the successful
  output. If time remains, demonstrate one malformed-input rejection and begin
  the reflection; otherwise those remain the next completion steps within this
  same assignment. Because the September checkpoint week begins September 28,
  an unfinished Lesson 12 becomes the checkpoint support target rather than
  spawning a fresh checkpoint project.

- September 23 Wednesday review: no student-authored artifact changed after the
  September 21 review; `lesson_12_pandas_exam_report.py` and
  `lesson-12-reflection.md` are still absent. The independent pandas example
  and completed Lesson 11 report both compile and run with their expected
  results. The repository-wide pytest run has five passing tests and seven
  expected failures from the retired, intentionally unfinished Lesson 8
  starter; those failures are historical and are not a Lesson 12 advancement
  signal. Lesson 12 remains the sole active assignment, with no new lesson or
  parallel SQL backlog. Use today's 60–90 minute independent session to create
  one small runnable slice: load `exams.csv`, print shape/columns/dtypes,
  require the exact three-column schema, explicitly select `Exam1` and
  `Exam2`, create `StudentMean` with `mean(axis=1)`, and print Sarah's complete
  row using `idxmax`. Debug from the first failing operation and rerun after
  each change. If that slice works, add one Boolean Series that returns the
  complete Alice/Sarah/Emma rows. Stop there if needed; performance bands,
  grouping, malformed-data evidence, and reflection remain later parts of the
  same Lesson 12 assignment. Before coding, answer from memory: what object
  does one-column selection return, why is `axis=1` correct here, and why does
  `idxmax` preserve row identity better than sorting for this task?

- September 21 Monday review: no student-authored artifact changed after the
  September 18 review, and `lesson_12_pandas_exam_report.py` and
  `lesson-12-reflection.md` remain absent. The independent pandas example runs
  successfully and the completed Lesson 11 submission compiles. Lesson 12
  therefore remains the sole active assignment; no new numbered lesson or
  parallel SQL work was opened. Today's 60–90 minute focused concept is
  **label-safe vectorized row analysis**: load `exams.csv`, validate the exact
  `Name`, `Exam1`, `Exam2` schema and required values, explicitly select the two
  exam columns, create `StudentMean` with `mean(axis=1)`, use `idxmax` to retain
  Sarah's complete row, and apply one Boolean Series to retain the complete
  Alice/Sarah/Emma rows. First make that valid-data path run and print those
  facts. Only then, if time remains, add performance bands and the grouped
  summary. Save validation and reflection work for Wednesday if the focused
  path uses the full session. This is a narrower milestone within Lesson 12,
  not a replacement assignment.

- September 18 Friday review: no student-authored file changed after the
  September 16 review, and `lesson_12_pandas_exam_report.py` and
  `lesson-12-reflection.md` are still absent. The independent pandas example
  continues to run under pandas 2.3.1, and the completed Lesson 11 submission
  still compiles. Lesson 12 therefore remains the only active assignment; no
  later numbered lesson, SQL extension, or parallel backlog was opened. Use
  today's 90–120 minute project session to produce one runnable vertical slice:
  load `exams.csv`, deliberately validate the exact three-column schema and
  required values, explicitly select `Exam1` and `Exam2`, create
  `StudentMean`, recover Sarah's complete top row without sorting, and print the
  complete rows for Alice, Sarah, and Emma. If that works, add performance
  bands and the three-row grouped summary, then save one malformed-input run
  and begin the reflection. Stop after the valid vertical slice if needed; it
  is the minimum evidence for the next review and remains part of the same
  Lesson 12 assignment.

- September 16 Wednesday review: no Lesson 12 submission or reflection has
  appeared since Monday. The published pandas example still runs under pandas
  2.3.1 and demonstrates labeled tables, complete-row Boolean filtering, and
  grouped aggregation. Lesson 12 remains the only active assignment; no new
  numbered lesson or parallel backlog was added. Today's 60–90 minute
  independent milestone is to implement a valid-data first pass in
  `lesson_12_pandas_exam_report.py`: inspect shape/columns/dtypes, explicitly
  select `Exam1` and `Exam2`, create `StudentMean` without a row loop, recover
  Sarah's complete top row without sorting, and filter the complete Alice,
  Sarah, and Emma rows. Then add the three performance bands and grouped
  summary, run one supplied malformed fixture through deliberate validation,
  and begin `lesson-12-reflection.md` with the five retrieval answers and a
  brief NumPy-versus-pandas comparison. If time is tight, stop after the valid
  first pass and save its output; schema and edge-case validation become
  Friday's continuation rather than a second assignment.

- September 14 Monday review: inspected the September 13 `Completed lesson 11`
  commit and reran the completed NumPy report, all six malformed CSV fixtures,
  and the independent pandas example. The valid matrix results and invariant
  checks pass, every malformed fixture is rejected at its intended boundary,
  and the pandas example runs successfully. No
  `lesson_12_pandas_exam_report.py` or Lesson 12 reflection exists yet, so
  Lesson 12 remains the single active 75–90 minute assignment. Today introduces
  only the focused DataFrame/Series, labeled selection, Boolean filtering, and
  grouped-summary concepts already published in the Lesson 12 artifact; no new
  numbered lesson or parallel backlog was added.

- September 13 student-directed release: activated Lesson 12 as the first
  pandas lesson. Replaced the stale Lesson 12 NumPy-refactor draft, which
  duplicated completed Lesson 11 work, with a self-contained DataFrame lesson
  using the familiar `exams.csv` facts. The active assignment is
  `lesson_12_pandas_exam_report.py`, covering labeled selection, derived
  columns, complete-row Boolean filtering, label-preserving maximum lookup,
  validation, performance bands, and grouped aggregation. Added an independent
  executable response-time example without supplying the exam solution.

- September 11 Friday review: `lesson_11_exam_matrix.py` and its active
  completion evidence are unchanged since the September 9 review;
  `lesson-11-reflection.md` is still absent. The valid program compiles and
  runs, all six malformed fixtures are rejected, and an independent
  constant-column case still reaches the intended zero-spread guard. The new
  `insertion_sort.c` file is separate algorithms-course practice and is not
  evidence for advancing the active data curriculum. No new numbered lesson or
  parallel pandas assignment was created. Today's 90–120 minute ongoing-project
  application is to finish the existing Lesson 11 deliverable: (1) return the
  already-computed `rows_abv_85` under `"qualifying score rows"`; (2) implement
  `format_output(records)` as presentation only and call it from `main`; (3)
  include the rejected Exam1 or Exam2 text in integer-conversion errors; and
  (4) create `lesson-11-reflection.md` with valid, malformed, and
  constant-column run evidence plus the reading and retrieval responses from
  the Lesson 19 companion. Suggested allocation: 15 minutes retrieval and
  output-contract tracing, 45–60 minutes implementation/debugging, 20 minutes
  edge-case runs, and 15–25 minutes reflection. Review this evidence before
  advancing to pandas.

- September 9 Wednesday review: no student-authored artifact changed after the
  September 7 review, so Lesson 11 remains active and no new numbered lesson or
  pandas assignment was published. Recompiled and reran
  `lesson_11_exam_matrix.py`: the valid data still produces the required matrix
  shape, axis reductions, top student, aligned mask, and standardized-column
  diagnostics. All six malformed fixtures are rejected at their intended
  boundaries, and an independent constant-column check confirms the pre-scaling
  zero-spread rejection. Today's 60–90 minute independent milestone is to (1)
  return `rows_abv_85` under `"qualifying score rows"`, (2) implement and call
  `format_output(records)` without recomputing analysis, (3) include the
  rejected Exam1 or Exam2 text in conversion errors, and (4) create
  `lesson-11-reflection.md` containing one valid run, one malformed run, one
  constant-column run, brief reading answers, and quiz answers. Retrieval check:
  explain why `axis=0` produces exam statistics, why one Boolean mask must index
  both names and score rows, and why scaler parameters must come from training
  data. Review that evidence before advancing to pandas.

- September 7 scheduled review: the latest committed Lesson 11 work closes the
  matrix-analysis blocker. `lesson_11_exam_matrix.py` now compiles and completes
  its valid run; it uses column means and population standard deviations
  (`axis=0`), rejects any zero-spread column before division, broadcasts across
  the full matrix, and verifies standardized column means and spreads with
  `np.allclose`. It also enforces the 2-D, name/row alignment, Boolean-mask, and
  mask-shape contracts, and applies the mask to both identities and score rows.
  All six malformed loader fixtures still reach their intended checks. The
  remaining completion items are narrow: implement `format_output(records)` and
  call it from `main`, include the rejected score text in conversion errors,
  save valid/malformed/constant-column evidence, and add
  `lesson-11-reflection.md`. Sunday is outside the Monday/Wednesday/Friday
  assignment cadence, so no competing lesson was published and Lesson 11
  remains active.

- September 6 scheduled review: new work in `lesson_11_exam_matrix.py` now
  correctly computes both exam means with `axis=0`, student means with
  `axis=1`, the top student (`Sarah`, `97.0`), and the aligned qualifying names
  (`Alice`, `Sarah`, and `Emma`). The valid run currently stops during
  standardization: both spreads and means use `axis=1`, producing one value per
  student, and `if exam1_std_dev == 0` compares an array in a scalar condition.
  Feature-wise scaling needs one mean and spread per exam column (`axis=0`), a
  zero-spread check before division, and one broadcasted standardized matrix.
  Still required are explicit shape/Boolean/`np.allclose` checks, applying the
  shared row mask to score rows as well as names, a structured analysis return
  consumed by `format_output`, rejected-value context, saved edge-case output,
  and `lesson-11-reflection.md`. All six malformed loader fixtures still reach
  their intended checks. Sunday is outside the Monday/Wednesday/Friday cadence,
  so no competing lesson was published; Lesson 11 remains active.

- September 5 scheduled review: no student-authored artifact changed after the
  September 4 review. Recompiled and reran `lesson_11_exam_matrix.py`; it still
  produces shapes `(5,)` and `(5, 2)`, followed by name count `5`, score axis-1
  size `2`, and `None`. This confirms that the immediate correction remains
  using score axis `0` for the row-alignment contract and returning analysis
  data instead of printing it. All six malformed loader fixtures still reach
  their intended checks. Saturday is outside the Monday/Wednesday/Friday
  assignment cadence, so no new lesson or duplicate exercise was published.
  Lesson 11 remains active; finish the existing matrix-analysis requirements
  and reflection before advancing.

- September 4 Friday review: `lesson_11_exam_matrix.py` now includes a new
  `analyze_data` function that converts the loaded records into aligned NumPy
  arrays. The valid run shows the correct shapes, `(5,)` for names and `(5, 2)`
  for scores, and all six malformed CSV fixtures still reach their intended
  loader checks. The current row-count comparison is not yet correct:
  `np.size(scores_array, axis=1)` returns the two exam columns, while the score
  row count is axis `0` and must equal `len(names_array)`. The function also
  prints internally and therefore returns `None`; a later presentation function
  should consume a structured analysis result. Friday is being used for
  catch-up, so no new lesson was published. Next, finish the explicit 2-D and
  alignment contracts, then add both axis means, `argmax`, the shared row mask,
  column standardization, and `np.allclose` diagnostics before writing the
  reflection or advancing.

- September 3 implementation review: `lesson_11_exam_matrix.py` now contains a
  working `load_data` function. It reads `exams.csv` with `csv.DictReader`,
  returns five aligned names and score pairs, identifies physical row numbers,
  and rejects the six supplied malformed fixtures for missing headers, missing
  columns, blank names, nonnumeric scores, out-of-range scores, and empty data.
  The program compiles and its valid output is correct. This is meaningful
  partial Lesson 11 evidence, not completion: it still needs 2-D NumPy array
  construction, explicit alignment and dimensionality checks, `mean(axis=0)`
  and `mean(axis=1)`, `argmax`, a shared Boolean row mask, column-wise
  standardization with zero-spread rejection, `np.allclose` diagnostics, an
  analysis/presentation boundary with a structured report, rejected-value text
  in conversion errors, and `lesson-11-reflection.md`. Thursday remains an
  implementation/debugging day, so no new lesson was published. Continue the
  existing Lesson 11 specification before advancing to fitted preprocessing or
  Pandas.

- September 2 student status update: Lesson 11 is now the active curriculum
  lesson, and the student plans to begin it on Thursday, September 3. Treat
  Lesson 19 as the cumulative publication number for the Lesson 11 topic
  (2-D matrix axes and feature-wise scaling), not as evidence that nineteen
  student lessons have been completed. Do not publish another lesson before
  reviewing the student's Lesson 11 work or receiving a completion update.

- September 2 scheduled lesson: the committed Lesson 10 analyzer demonstrates
  enough mastery to advance: it has meaningful loading, analysis, and
  presentation functions; returns a structured report; preserves aligned
  masking; vectorizes standardization; rejects zero spread; and uses `argmax`
  to recover `Emma 98`. Published Lesson 19 on 2-D matrix axes and
  feature-wise scaling. Its `lesson_11_exam_matrix.py` exercise carries the
  remaining explicit shape, Boolean-mask, contextual-error, and floating-point
  diagnostics into the new matrix setting. The next review should inspect the
  matrix program, valid and malformed runs, axis output shapes, column-scaling
  checks, and `lesson-11-reflection.md` before advancing to fitted train/test
  preprocessing.

- September 1 scheduled review: meaningful refactoring evidence now exists in
  `lesson_10_numpy_scores.py`. The program has separate loading, analysis, and
  presentation functions; analysis returns a structured dictionary without
  printing; presentation uses that report; and the valid run still produces
  all expected results, including `Emma 98`. Independent temporary fixtures
  confirm that malformed integer input and constant scores are rejected. The
  malformed error identifies physical row 2 but does not yet include the
  rejected text. Explicit aligned-shape, Boolean-mask-dtype, and `np.isclose`
  checks are also still absent, as is `lesson-10-reflection.md` with saved run,
  reading, and quiz evidence. Honored Tuesday's implementation/debugging role
  by publishing no new lesson; Lesson 18 remains the active completion path.
  Wednesday should review these final contract items before deciding whether
  to advance to two-dimensional arrays.

- August 31 scheduled lesson: new student work in
  `lesson_10_numpy_scores.py` now rejects zero spread and uses `argmax` to
  recover `Emma 98`; the valid program compiles and produces the expected
  facts. Published Lesson 18 as Monday's focused refactoring lesson on
  loading/analysis/presentation boundaries, structured return contracts,
  executable shape and floating-point invariants, and reusable preprocessing.
  It preserves the Lesson 10 analyzer rather than creating another exercise or
  advancing to 2-D arrays. Remaining evidence is three meaningful functions,
  explicit shape/mask and `np.isclose` checks, rejected-value context,
  malformed/constant runs, and `lesson-10-reflection.md`.

- August 30 scheduled review: no student-authored artifact changed after the
  August 29 checkpoint. Recompiled and reran `lesson_10_numpy_scores.py` and
  the Lesson 17 diagnostic example successfully. The analyzer still shows
  correct aligned arrays, shared masking, and vectorized standardization, but
  the remaining acceptance evidence is unchanged: function/presentation
  boundaries, explicit shape and `np.isclose` checks, zero-spread rejection,
  `argmax` identity recovery, bad-value context, malformed/constant-data runs,
  and `lesson-10-reflection.md`. Sunday is outside the active
  Monday/Wednesday/Friday assignment cadence, so no Lesson 18 or duplicate
  exercise was published. Monday should review any new evidence first; if none
  appears, keep the work focused on completing this contract rather than
  advancing to two-dimensional arrays or Pandas.

- August 29 scheduled review: no student-authored artifact changed after the
  August 28 checkpoint. Re-ran and compiled `lesson_10_numpy_scores.py`
  successfully on `scores_valid.csv`; its valid output still demonstrates
  aligned one-dimensional arrays, a shared Boolean mask, and vectorized
  standardization with mean approximately zero and population standard
  deviation one. `lesson-10-reflection.md` remains absent, and the code still
  lacks function/presentation boundaries, explicit shape/mask and `np.isclose`
  diagnostics, zero-spread rejection, `argmax` identity recovery, bad-value
  context, and saved malformed/constant-data evidence. Saturday is outside the
  active Monday/Wednesday/Friday assignment cadence, so no Lesson 18 or
  duplicate exercise was published. The next scheduled decision should review
  this same evidence before advancing to two-dimensional arrays.

- August 28 scheduled review: no student-authored artifact changed after the
  August 27 review. Re-ran `lesson_10_numpy_scores.py` successfully on
  `scores_valid.csv`; it still demonstrates correct aligned one-dimensional
  arrays, Boolean masking, and vectorized standardization. The remaining
  Lesson 10 criteria are unchanged: meaningful function and presentation
  boundaries, explicit shape/mask and `np.isclose` diagnostics, zero-spread
  rejection, `argmax` identity recovery, inclusion of the bad value in
  conversion errors, malformed/constant-data run evidence, and
  `lesson-10-reflection.md`. Honored the Friday catch-up rule by publishing no
  Lesson 18 or second integrated exercise. Lesson 17 remains the self-contained
  75–90 minute teaching and completion route for the active Lesson 10 analyzer.

- August 27 scheduled review: a genuine partial Lesson 10 submission now exists
  in `lesson_10_numpy_scores.py`. It compiles and runs successfully on
  `scores_valid.csv`, validates headers, blank names, integer conversion, score
  range, and empty input with physical row numbers; constructs aligned
  one-dimensional arrays; reports the expected `(7,)` metadata, mean, and
  population standard deviation; applies one aligned above-mean mask; and uses
  a vectorized expression to produce standardized mean approximately zero and
  population standard deviation exactly one. Remaining acceptance criteria are
  function decomposition and a presentation boundary, explicit shape/mask
  diagnostics with `np.isclose`, zero-spread rejection, `argmax` identity
  recovery, bad-value text in conversion errors, malformed/constant-data run
  evidence, and `lesson-10-reflection.md`. Honored Thursday's completion/support
  role by publishing no Lesson 18 or duplicate assignment. Friday should remain
  a focused Lesson 10 completion day rather than an advance to 2-D arrays.

- August 26 student correction: Lesson 9 was already finished before beginning
  Lesson 10. Record Lesson 9 as complete and stop carrying its optional
  contextual-validation/reflection items as active gaps or advancement gates.
  Lesson 10 is the active assignment.

- August 26 scheduled lesson: no student-authored artifact changed after the
  August 25 checkpoint; `lesson_10_numpy_scores.py` and
  `lesson-10-reflection.md` remain absent. Published Lesson 17 as Wednesday's
  focused reinforcement on scalar broadcasting, vectorized standardization,
  `np.isclose` diagnostics, shape contracts, and linear transformation-pipeline
  complexity. It retains the single Lesson 10 analyzer deliverable and uses the
  current `Gam,eight` row as malformed-input evidence rather than advancing to
  2-D arrays or Pandas. Added an independent executable diagnostic example.
  Next review should inspect the analyzer, valid/malformed/constant-score runs,
  contextual row errors, and reflection before advancement.

- August 25 scheduled review: no student-authored artifact changed after the
  August 24 lesson. `lesson_10_numpy_scores.py` and
  `lesson-10-reflection.md` remain absent. Honored Tuesday's explicit
  implementation/debugging role by publishing no Lesson 17 or duplicate
  assignment; Lesson 16 remains the active, self-contained 75–90 minute route
  through the Lesson 10 analyzer. Re-ran and compiled its executable example
  successfully. Wednesday should inspect the analyzer, valid/malformed/
  constant-score evidence, contextual row errors, and reflection before
  deciding whether to reinforce or advance.

- August 24 scheduled lesson: no student-authored artifact changed after the
  August 23 review, so the Lesson 10 NumPy analyzer and reflection remain
  absent. Published Lesson 16 as a focused Monday reinforcement on array
  boundary contracts, shared-mask invariants, incremental verification,
  standardization output checks, and identity recovery with `argmax`. It keeps
  `lesson_10_numpy_scores.py` as the single integrated deliverable rather than
  advancing to 2-D arrays or creating a competing project. Added and ran an
  independent executable mask-contract example. Next review should inspect the
  analyzer, valid/malformed/constant-data evidence, and reflection before
  advancing.

- August 23 scheduled review: no student-authored artifact changed after the
  August 22 review. `lesson_10_numpy_scores.py` and
  `lesson-10-reflection.md` are still absent, while the completed
  `lesson_10_candidate_practice.py` and the Lesson 10 teaching example both
  compile and run successfully. Sunday is outside the active
  Monday/Wednesday/Friday assignment cadence, so no duplicate lesson or new
  exercise was published. Lesson 10 remains the active self-contained
  80–90 minute assignment. Monday should first inspect for the NumPy program,
  valid and malformed-input output, aligned-mask and zero-variance evidence,
  and the reflection; use that evidence to decide whether to reinforce Lesson
  10 or advance to two-dimensional arrays and axes.
- August 22 mathematics-format update: the student reports that dense notation
  and rendered equation blocks in assignment Markdown are unreadable. Replaced
  Lesson 10's embedded standardization derivation with a direct Penn State STAT
  200 z-score section, a plain-text operational rule, a small numeric check,
  and three guiding questions. Future lessons should link one exact external
  page or chapter and keep only concise plain-language mathematical intuition
  in the project artifact.
- August 22 scheduled review: no new Saturday lesson was published because the
  active cadence assigns substantial work only on Monday, Wednesday, and
  Friday. Verified that `lesson_10_candidate_practice.py` now fully satisfies
  its whole-record minimum-scan contract: it rejects empty input, initializes
  from the first record, compares `validation_mse`, returns the complete model
  dictionary, and prints only in the main block. The current `scores.csv`
  deliberately contains `Gam,eight` on physical row 9; the Lesson 9 pipeline
  rejects it with `ValueError`, but the message still lacks row/value context.
  Lesson 10 remains the active self-contained assignment. Next review should
  inspect `lesson_10_numpy_scores.py` and the Lesson 10 reflection/output
  evidence, while retaining contextual CSV errors as a cumulative validation
  gap.
- August 22 learning evidence: `lesson_10_candidate_practice.py` correctly
  rejects empty input, initializes from the first record, compares the numeric
  `validation_mse` field, and replaces the candidate with the whole model
  dictionary. The remaining small contract fix is to return the candidate and
  print it only in the main block. The student reports that this pattern is
  beginning to click and explicitly requests several more varied repetitions
  in future lessons. Preserve this as a spiral-review requirement.
- August 21 student-directed advancement: the Lesson 9 normal-input pipeline
  now runs successfully with three meaningful boundaries: CSV loading, report
  calculation, and formatted presentation. It prints the required count,
  two-decimal mean, highest student, input-ordered above-mean names, and correct
  score-band counts. The student explicitly requested advancement to Lesson 10
  and additional practice with the hardest pattern: maintaining a whole record
  while comparing one numeric field. Activated the existing Lesson 10 NumPy
  lesson and added a required, fresh minimum-record scan over model-result
  dictionaries. Lesson 9 contextual row/range validation and reflection remain
  cumulative evidence gaps rather than blockers to this requested advancement.
- August 21 scheduled review: new student work meaningfully improves the Lesson
  9 contract. `report()` now returns a complete dictionary containing the count,
  mean, highest-scoring record fields, above-mean names, and all four score-band
  counts, and a third `format_output()` boundary has been started. The program
  currently does not compile: the first formatting line nests double quotes
  inside a double-quoted f-string (`results["Count"]`), producing
  `SyntaxError: f-string: unmatched '['`. The formatter also refers to
  `records`, which is not one of its parameters, and overwrites the supplied
  `results` rather than formatting that argument. Score-range validation,
  physical-row context for malformed values, valid/malformed saved output, and
  `lesson-09-reflection.md` remain absent. Friday is therefore a focused
  catch-up day rather than a new Lesson 16. Preserve the student's code for
  debugging; after it compiles, review the full formatted report and validation
  behavior before advancing.

- August 20 scheduled review: no student-authored artifact changed after the
  August 19 lesson. The current pipeline still prints the correct above-mean
  names followed by `None`; it does not expose the full report, validate the
  `0..100` score range with row context, or provide the required reflection and
  saved valid/malformed runs. Thursday is reserved for implementation,
  debugging, and recovery, so no Lesson 16 or duplicate assignment was
  published. Lesson 15 remains the active self-contained 75–90 minute lesson.
  Its executable contract example and the student pipeline were rerun and
  compiled successfully. Next review should inspect the same completion
  evidence before deciding whether Friday is a new lesson or catch-up.

- August 19 scheduled lesson: no student-authored artifact changed after the
  August 18 review, so Lesson 9 remains partially complete. Published Lesson 15
  as a focused Wednesday reinforcement on return-value contracts, structured
  report dictionaries, computation/presentation separation, contextual row
  validation, and correctness of a linear best-record scan. It edits the same
  `lesson_09_score_pipeline.py` deliverable rather than opening a new project or
  advancing to NumPy. Added an independent executable contract example. Next
  review should require the complete returned report, a separate presentation
  boundary, `0..100` validation with row context, valid/malformed output, and
  the reflection before advancement.

- August 18 scheduled review: `lesson_09_score_pipeline.py` is now a genuine
  partial submission. It successfully uses `csv.DictReader`, validates required
  columns and nonempty data, converts scores, preserves name/score pairing, and
  correctly keeps an entire record dictionary as the maximum candidate. The
  normal run exits successfully and finds the correct above-mean names. It does
  not yet return or print the required report: it prints only the above-mean
  list followed by `None`; count, rounded mean, highest student, and band counts
  are computed or accumulated but never exposed. It currently has two
  meaningful functions rather than three, does not reject scores outside
  `0..100`, and conversion/blank-name failures do not identify the data row.
  `lesson-09-reflection.md` and saved valid/malformed outputs remain absent.
  Tuesday is reserved for completion and debugging, so no new lesson or second
  assignment was published. Finish the existing Lesson 9 report boundary and
  validation behavior before advancement.
- August 17 scheduled lesson: no student-authored artifact changed after the
  August 16 checkpoint, and the Lesson 9 implementation, outputs, and
  reflection remain absent. Published Lesson 14 as a bounded Monday
  reinforcement on accumulator state, loop invariants, and the distinction
  between opening a file once and traversing stored records twice. It continues
  the same `lesson_09_score_pipeline.py` deliverable rather than adding a
  second project or advancing to NumPy/Pandas.

- Current state: "Lesson 9 active; Monday/Wednesday/Friday assignment cadence in
  effect, with Tuesday/Thursday reserved for completion and support."
- August 16 scheduled review: no student-authored artifact changed after the
  August 15 checkpoint. `lesson_09_score_pipeline.py`, the reflection, and
  saved valid/malformed-input evidence remain absent. Sunday is outside the
  Monday/Wednesday/Friday assignment cadence, so no duplicate lesson or new
  workload was published. The existing Lesson 9 remains the active,
  self-contained 75–90 minute assignment and already includes all required
  curriculum components. Monday's decision should begin by reviewing any new
  Lesson 9 evidence; without it, keep reinforcement focused and bounded.
- August 15 scheduled review: no student-authored artifact changed after the
  August 14 checkpoint. `lesson_09_score_pipeline.py`, the reflection, and
  saved valid/malformed-input evidence remain absent. Saturday is outside the
  Monday/Wednesday/Friday assignment cadence, so no duplicate lesson or new
  workload was published. The existing Lesson 9 remains the active,
  self-contained 75–90 minute assignment, and its executable example was
  rerun successfully. The next scheduled assignment decision should review
  Lesson 9 completion evidence before advancing.
- August 14 scheduled review: no student-authored artifact changed after the
  August 13 checkpoint. `lesson_09_score_pipeline.py`, the reflection, and
  saved valid/malformed-input evidence remain absent. Friday is therefore a
  catch-up day under the active schedule rather than a third new assignment.
  The existing Lesson 9 remains the self-contained 75–90 minute lesson; its
  executable example was rerun successfully. Do not advance until the
  implementation demonstrates meaningful function boundaries, `DictReader`,
  contextual validation, the exact report facts, and a malformed-input run.
- August 13 scheduled review: no student-authored artifact changed after the
  August 12 review. The Lesson 9 implementation, reflection, and saved valid
  and malformed-input runs remain absent. Because Thursday is an explicit
  completion/support day, no duplicate lesson or new assignment was published.
  Friday should remain catch-up unless complete Lesson 9 evidence appears.
- August 12 scheduled review: the finals-week hold is confirmed ended, but no
  Lesson 9 submission artifact is present yet: `lesson_09_score_pipeline.py`,
  valid and malformed-input runs, and `lesson-09-reflection.md` are all absent.
  Lesson 9 was activated only on August 11, so no additional lesson was
  published today. Continue the existing 75–90 minute Lesson 9 assignment and
  review its evidence before advancing; prepublished Lessons 10–13 are not
  completion evidence.
- August 3 scheduled review: no new student lesson artifacts appeared after
  the August 2 review. In accordance with the finals-week hold, no Monday plan,
  Lesson 14, replacement quiz, or additional assignment was published.
- August 4 scheduled review: `lesson_8_csv_code.py` now parses the decimal
  numeric fields with `float`, builds one dictionary per student, preserves
  input order in a list, and runs successfully. This is meaningful progress on
  the active schema-driven CSV assignment. The prediction, validation,
  residual metrics, reusable functions, and reflection are not yet present.
  The finals-week hold remains active, so no new lesson or catch-up work was
  published.
- August 5 scheduled review: no project files changed after the August 4
  inspection, and no explicit request to end the finals-week hold is present.
  No Lesson 14, weekly plan, quiz, assessment, or additional catch-up work was
  published. Lessons 9–13 remain available at the student's existing pace.
- August 6 scheduled review: no new student-authored lesson artifacts or
  explicit request to end the finals-week hold appeared. In accordance with
  the hold, no Lesson 14, quiz, assessment, or additional catch-up work was
  published. The partial Lesson 13 CSV submission remains the newest evidence.
- August 8 scheduled review: no project artifacts changed after the August 7
  automation run, and no explicit request to end the finals-week hold is
  present. No Lesson 14, quiz, assessment, or additional catch-up work was
  published. Lessons 9–13 remain the available catch-up queue.
- August 10 scheduled review: no student-authored project artifacts changed
  after the previous review, and no explicit request to end the finals-week
  hold is present. No Lesson 14, weekly plan, quiz, assessment, or additional
  catch-up work was published. Lessons 9–13 remain available without a new
  deadline.
- August 11 scheduled review: no student-authored project artifacts changed
  after the August 10 review, and no explicit request to end the finals-week
  hold is present. In accordance with the hold, no Lesson 14, quiz, assessment,
  or additional catch-up work was published. The partial Lesson 13 CSV
  submission remains the newest evidence, and Lessons 9–13 remain available
  without a new deadline.

- Lesson 1 was published on Monday, July 20, 2026.
- The starter now contains implementations of `calc_mean`, `population_variance`, `linear_search`, and `score_report`.
- Running `lesson-01-score-analyzer-starter.py` now produces a sensible sample report for the suggested dataset.
- This is enough evidence to begin the Tuesday verification lesson, but not enough to advance beyond it yet.
- Artifact gaps remain around formal tests, saved report runs, reading responses, and written mathematical explanation.
- No new submission artifacts were present on July 23, so advancement to z-scores is not justified.
- Lesson 4 is a Thursday adequacy audit: it strengthens the same missing verification work rather than opening a new assignment track.
- Friday, July 24, 2026 is now treated as a flex/catch-up day under the revised 4-day schedule.
- Lesson 5 is a light Friday checkpoint that adds an independent pairwise variance oracle to the same cumulative harness; it does not open a new assignment track.
- A new `test_lesson_01_score_analyzer.py` appeared by July 25. It identifies relevant cases and imports the analyzer, but then redefines all four imported functions and contains no executable assertions.
- Lesson 6 uses this evidence for targeted reinforcement on test boundaries, independent expected values, and executable `unittest` cases.
- By July 26, the test file had improved substantially: it now calls the imported analyzer functions and contains five passing pytest-style tests.
- The required `unittest` runner still discovers zero tests because the checks are top-level functions rather than methods of a `unittest.TestCase`.
- Lesson 7 targets this runner mismatch and adds an explicit collection-count contract.
- Current state: "Lesson 7 published; assertions pass under pytest, but unittest discovery remains incomplete."
- Curriculum-direction override from student feedback: the repeated testing sequence is no longer productive and should stop here.
- Next state: trial a small, highly scaffolded real-data regression lesson, then recalibrate from the student's experience.
- Mathematics-format override: future lessons should prioritize Python/data-science/ML implementation. State necessary math prerequisites briefly and point to a book section, problem set, or reputable video instead of embedding long derivations.
- The student reviewed the first Lesson 8 and reported that it was much too
  advanced. That version has been replaced rather than assigned.
- The student then clarified that mean and squared-error calculations are
  already understood; the actual weakness to target is completing coding
  assignments.
- Lesson 8 was revised again into a coding-first prediction evaluator. The math
  helper is supplied, while the assignment targets four function contracts,
  list/dictionary transformations, validation, report construction, and a
  linear maximum scan.
- Current state: "Coding-first Lesson 8 published; four checkpoints available,
  with a two-checkpoint reduced path."
- Confirmed curriculum direction: programming fluency is the primary near-term
  goal. Subsequent lessons should progress through core Python, NumPy, Pandas,
  and ML libraries using cumulative coding assignments and one new library layer
  at a time.
- The student completed the two reduced-path functions correctly in about three
  minutes and reported that the workload was too small to improve coding
  fluency. Those functions are now recorded as a completed warm-up.
- Lesson 8 now uses a 45–60 minute core-Python CSV pipeline as its main
  assignment: file loading, schema validation, type conversion, non-mutating
  record transformation, aggregation, report formatting, and debugging against
  seven supplied acceptance tests.
- The student requested an assignment-first workflow without initial starter
  architecture, function signatures, TODOs, or tests. The generated pipeline
  starter and tests are retired from the active assignment and should not be
  used unless the student later requests scaffolding.
- Current state: "Lesson 8 warm-up complete; unscaffolded CSV pipeline
  specification active."
- August 11 interactive review: `lesson_8_csv_code.py` now completes the active
  unscaffolded Lesson 8 pipeline. Verified output is mean error `-1.75`, MSE
  `4.234375`, eight predictions within five points, and Ben as the largest
  squared error at `10.5625`.
- The student confirmed that this assignment's intensity and iterative
  debugging were exactly the desired methodology. Productive difficulty came
  from designing a list-of-dictionaries representation, separating record-level
  transformations from dataset-level aggregation, correcting indentation and
  accumulator scope, and tracking a maximum record.
- On July 28, `lesson_2_csv.py` provided new completion evidence: it correctly
  reads `scores.csv`, converts scores to integers, extracts names, and filters
  scores above 85.
- That script repeats the file-reading block three times and keeps all logic at
  module level. Lesson 9 advances from CSV syntax to reusable functions,
  validation, and single-pass aggregation without supplying architecture.
- Current state: "Lesson 9 published; working CSV basics evidenced, structured
  pipeline assignment active."
- By July 29, `lesson_2_csv.py` had been improved to open the CSV once and
  compute mean, median, variance, and standard deviation from aligned values.
- A new `lesson_3_numpy_intro.py` correctly creates a one-dimensional NumPy
  array and confirms that `ndarray.mean()` matches a manual mean calculation.
- The full Lesson 9 pipeline artifact, malformed-input evidence, and reflection
  are still absent, so reusable decomposition and validation remain unverified.
- Lesson 10 makes a calibrated first NumPy step: array metadata, elementwise
  operations, Boolean masks, alignment, and standardization. It cumulatively
  retains CSV validation instead of treating Lesson 9 as mastered.
- Current state: "Lesson 10 published; basic array creation evidenced, NumPy
  masking and structured CSV-to-array analysis active."
- By July 30, `lesson_4_numpy.py` correctly demonstrated three Boolean mask
  patterns, including a compound inclusive-range condition. The expanded
  `lesson_3_numpy_intro.py` also created a 2-D array and correctly inspected
  shape `(3, 3)`, integer dtype, and `ndim == 2`.
- `lesson_4_numpy_asgn.py` contains only the assignment description, so
  aggregation, aligned reporting, and edge-case behavior are not yet evidenced.
- Lesson 11 advances narrowly to 2-D axes and indexed reductions while
  retaining CSV validation, aligned masking, and column standardization.
- Current state: "Lesson 11 published; Boolean masking and 2-D metadata
  evidenced, axis-wise aggregation and argmax assignment active."
- Student pacing update on July 30: stop publishing lessons for the remainder
  of this week. The student is also completing assignments in the separate
  scheduled weekly Python/data-science/ML project and plans to work on Lessons
  9–11 over the weekend.
- Friday, July 31 is explicitly a flex/recovery day. Do not publish Lesson 12.
- Resume on Monday, August 3 by inspecting the submitted Lesson 9–11 artifacts
  first. Reinforce incomplete work rather than advancing automatically.
- July 31 review found substantial new work in `lesson_4_numpy_asgn.py`. It
  successfully reads `exams.csv` once, builds a `(5, 2)` integer array, extracts
  columns, constructs per-exam masks, combines masks without losing name/row
  alignment, and computes correct extrema and descriptive summaries.
- This submission is meaningful partial evidence for Lessons 10–11, but it does
  not yet implement axis-based row/column means, `argmax` identity recovery,
  column standardization, input validation, or reusable function boundaries.
- `lesson_3_numpy_intro.py` currently has a stray `-` on line 27, so the
  repository's student Python set does not compile cleanly. Preserve it as a
  small debugging target for the weekend rather than silently editing it.
- Current state: "July 31 flex review complete; partial 2-D NumPy submission
  runs, with axes, validation, standardization, decomposition, and one syntax
  repair still outstanding. Lesson 12 remains deferred until Monday."
- August 1 review found `lesson_8_csv_code.py`, which correctly begins reading
  the student dataset but fails immediately because decimal `Hours` values such
  as `3.5` are parsed with `int`. The stray `-` remains in
  `lesson_3_numpy_intro.py`; the partial exam script still runs successfully but
  lacks reusable functions, validation, axis reductions, `argmax`, and column
  standardization.
- Lesson 12 is a focused reinforcement lesson on explicit data contracts,
  function boundaries, validation, axis reductions, and standardization. Pandas
  remains deferred until this reliable NumPy pipeline is evidenced.
- Current state: "Lesson 12 published; reliable NumPy pipeline refactor active."
- August 2 review found no new artifacts or edits after Lesson 12. The same
  syntax error and NumPy acceptance gaps remain, and `lesson_8_csv_code.py`
  still fails at `int("3.5")`.
- Lesson 13 uses that concrete attempt for a core-Python lesson on schema
  dictionaries, `DictReader`, contextual validation, residual bias, and a
  one-pass worst-error scan. Pandas remains deferred, while Lesson 12 stays
  available as the parallel NumPy refactor.
- Current state: "Lesson 13 published; schema-driven CSV prediction evaluator active."

## Concepts introduced so far

- arithmetic mean as a balance point
- population variance as average squared deviation from the mean
- linear search over an unsorted list
- squared loss and the mean as the optimal constant predictor
- interpreting variance as the mean baseline's squared error
- numerical testing with tolerances
- statistical invariants
- squared-error decomposition around the mean
- loop-invariant proof of linear-search correctness
- example tests versus property tests
- input-space partitioning
- translation invariance of population variance
- expected comparison count in linear search
- transformation contracts and preprocessing leakage
- affine mean and variance transformations
- test adequacy through temporary fault injection
- sets for coverage bookkeeping
- independent test oracles
- pairwise population-variance identity
- nested-loop pair enumeration
- Python name binding and import shadowing
- system-under-test boundaries
- exact, approximate, and exception assertions
- hash-set coverage ledgers
- test collection, execution, and assertion contracts
- detection probability `1 - (1-p)^k`
- depth-first traversal of nested test suites
- translating function contracts into code
- transforming lists of dictionaries
- prediction/observation alignment
- non-mutating report construction
- input validation
- linear maximum scan
- one-pass CSV extraction with several statistical summaries
- NumPy one-dimensional array creation
- NumPy mean calculation checked against a manual calculation
- simple and compound NumPy Boolean masks
- two-dimensional array construction and metadata inspection
- row-wise and column-wise aggregation
- indexed reductions with `argmax`
- array shape, dimensionality, size, and dtype
- elementwise arithmetic and Boolean masking
- population standardization
- aligned multi-array filtering

## Concepts with evidence of mastery

- Working implementations of mean, population variance, linear search, and `score_report` are present.
- The integrated report runs successfully on the sample dataset and returns the required fields.
- Full mastery is not yet artifact-verified because systematic tests, reading responses, and written derivations are not yet saved in the repository.
- The student has identified six appropriate test partitions in comments and created the expected test filename.
- The student removed the shadowing analyzer copies and wrote five correct basic assertions.
- Pytest executes all five current assertions successfully.
- No regression concepts are marked mastered until the Lesson 8 output and
  interpretation are submitted.
- The student correctly implemented ordered dictionary-value extraction and a
  list-comprehension prediction transformation.
- The student completed the Lesson 8 CSV prediction evaluator using numeric
  conversion, record dictionaries, prediction/error fields, aggregation,
  conditional counting, and a linear maximum scan.
- The student can use `csv.reader`, skip a header, convert score strings to
  integers, preserve input order, and filter values with a condition.
- The revised CSV script opens the file once and reuses the collected scores
  for mean, median, variance, and standard-deviation calculations.
- The student can create a one-dimensional NumPy array and compute its mean.
- The student can construct Boolean masks with `<`, `>=`, and a compound
  inclusive interval.
- The student can construct a 2-D NumPy array and inspect its shape, dtype, and
  number of dimensions.
- The student can load the exam CSV into a `(5, 2)` integer matrix, extract
  columns, construct and combine Boolean masks, and preserve name alignment
  while reporting matching rows.
- The student can compute correct per-column minima, maxima, means, medians,
  and population standard deviations for the supplied exam data.

## Concepts awaiting evidence of mastery

- floating-point testing with tolerances
- invariants for statistical code and linear search
- artifact review of mathematics, tests, reading responses, and reflection
- dictionary lookup and complexity reasoning in the next advancement lesson
- writing assertions that exercise imported production functions rather than local copies
- using an independent oracle without duplicating the implementation
- writing tests discoverable by the required `unittest` runner
- checking collected-test counts before trusting a green result
- implementing multi-step functions from written contracts
- choosing loop state and intermediate variables
- preserving input/output alignment
- dictionary lookup and list-traversal complexity
- train/test separation and fitted regression are intentionally deferred
- decomposing a working script into reusable loading, computation, and
  presentation functions
- schema and row validation with `csv.DictReader`
- single-pass aggregation without repeated file reads
- organizing CSV work into reusable functions
- explicit CSV schema and row validation
- inspecting NumPy array metadata
- vectorized arithmetic and Boolean-mask selection
- preserving alignment across multiple NumPy arrays
- handling zero variance during standardization
- choosing the correct axis for row-wise versus column-wise aggregation
- preserving row/name alignment through a mask
- recovering record identity with `argmax`
- decomposing the exam program into reusable functions with guarded output
- validating headers, row widths, names, numeric conversion, score ranges, and
  empty input
- column-wise standardization and explicit zero-variance handling
- repairing and rerunning the syntax check for `lesson_3_numpy_intro.py`
- schema-driven numeric conversion with parser-function dictionaries
- contextual row and field validation with `csv.DictReader`
- residual sign and mean residual as a directional-bias diagnostic

## Latest hold-period evidence

- The August 10 repository review found no new student-authored artifacts and
  no explicit release from the finals-week hold. The partial Lesson 13 CSV
  submission remains the newest evidence; no new lesson was assigned.
- The August 8 repository review found no project changes after the August 7
  automation run and no explicit release from the finals-week hold. No new
  lesson was assigned.
- The August 6 repository review found no new student-authored artifacts or
  explicit release from the finals-week hold. No new lesson was assigned.
- The August 5 repository review found no new student-authored artifacts or
  edits since the August 4 review. The hold remains active.
- The August 4 run of `lesson_8_csv_code.py` succeeds and prints Chen's parsed
  record with decimal-valued numeric fields.
- Newly evidenced: correct decimal parsing, per-row dictionary construction,
  ordered record collection, and successful CSV traversal.
- Still unevidenced for Lesson 13: the fixed prediction formula, schema lookup,
  contextual validation, residual calculations, worst-error scan, reusable
  function boundaries, exact acceptance values, and reflection.
- No action is required during the hold. When the student explicitly resumes,
  review this partial submission before deciding whether to reinforce Lesson 13
  or advance.

## Lesson sequence

### Lesson 1 - Descriptive Statistics, Mean Baselines, and Linear Search

- Status: published and awaiting submission
- Date published: 2026-07-20
- Artifact: [lesson-01-descriptive-statistics-linear-search-loss.md](</Users/gamlielibn/Documents/Grad School Prep/lesson-01-descriptive-statistics-linear-search-loss.md>)
- Starter scaffold: [lesson-01-score-analyzer-starter.py](</Users/gamlielibn/Documents/Grad School Prep/lesson-01-score-analyzer-starter.py>)
- Focus:
  - implement explicit Python for mean, variance, and linear search,
  - derive why the arithmetic mean minimizes squared error,
  - connect variance to mean-squared-error baseline behavior,
  - analyze correctness and complexity of linear search,
  - complete the integrated score-analyzer exercise without a provided full solution.

### Lesson 2 - Verifying Statistical Code with Invariants

- Status: assigned; evidence incomplete
- Date published: 2026-07-21
- Artifact: [lesson-02-verifying-statistical-code-and-invariants.md](</Users/gamlielibn/Documents/Grad School Prep/lesson-02-verifying-statistical-code-and-invariants.md>)
- Focus:
  - verify the completed `score_report`,
  - test floating-point results with tolerances,
  - use statistical and loop invariants as correctness checks,
  - derive `MSE(c) = Var(x) + (mu - c)^2`,
  - distinguish legitimate training-mean baselines from test leakage.

### Lesson 3 - Property-Based Testing for Statistical Code

- Status: assigned; evidence incomplete
- Date published: 2026-07-22
- Artifact: [lesson-03-property-based-testing-statistical-code.md](</Users/gamlielibn/Documents/Grad School Prep/lesson-03-property-based-testing-statistical-code.md>)
- Focus:
  - turn statistical invariants into executable tests,
  - partition the analyzer input space,
  - derive and test variance translation invariance,
  - connect transformation contracts to ML preprocessing,
  - finish the missing verification harness without a full supplied solution.

### Lesson 4 - Test Adequacy with Affine Invariants

- Status: active
- Date published: 2026-07-23
- Artifact: [lesson-04-test-adequacy-affine-invariants.md](</Users/gamlielibn/Documents/Grad School Prep/lesson-04-test-adequacy-affine-invariants.md>)
- Focus:
  - determine whether the test oracle rejects plausible faults,
  - derive and test `Var(aX+b) = a^2 Var(X)`,
  - connect feature units to distance and optimization behavior,
  - use a set to audit input-partition coverage,
  - finish the shared Lessons 2–4 verification submission.

### Lesson 5 - Independent Test Oracles with Pairwise Variance

- Status: active flex-day checkpoint; evidence incomplete
- Date published: 2026-07-24
- Artifact: [lesson-05-independent-oracles-pairwise-variance.md](</Users/gamlielibn/Documents/Grad School Prep/lesson-05-independent-oracles-pairwise-variance.md>)
- Focus:
  - verify variance using a computationally independent pairwise formula,
  - derive `Var(X) = [1/(2n^2)] sum_i sum_j (x_i-x_j)^2`,
  - connect pairwise squared distances to scale-sensitive ML behavior,
  - analyze the `O(n^2)` nested-loop oracle,
  - add a compact flex-day checkpoint to the existing verification harness.

### Lesson 6 - Testing Boundaries and Expected Values

- Status: active targeted reinforcement
- Date published: 2026-07-25
- Artifact: [lesson-06-testing-boundaries-and-expected-values.md](</Users/gamlielibn/Documents/Grad School Prep/lesson-06-testing-boundaries-and-expected-values.md>)
- Focus:
  - repair the attempted test file so it calls imported analyzer functions,
  - prevent local definitions from shadowing the system under test,
  - use exact, approximate, and exception assertions,
  - retain the independent pairwise oracle,
  - audit behavioral partitions with a set.

### Lesson 7 - Test Discovery and Detection Probability

- Status: active targeted reinforcement
- Date published: 2026-07-26
- Artifact: [lesson-07-test-discovery-and-detection-probability.md](</Users/gamlielibn/Documents/Grad School Prep/lesson-07-test-discovery-and-detection-probability.md>)
- Focus:
  - convert the five passing pytest-style functions into discoverable `unittest` methods,
  - treat collection count as part of the test contract,
  - derive fault-detection probability across independent cases,
  - connect executed sample counts to trustworthy ML evaluation,
  - analyze DFS traversal of nested test suites.

### Lessons 2–7 curriculum note

- Status: retired as a required sequence after student feedback on 2026-07-26
- Preserve the concepts and completed work, but do not require the remaining testing artifacts before moving forward.
- Return to testing only when a concrete project creates a natural need for it.

### Lesson 8 - Code a Prediction Evaluator

- Status: completed and interactively verified on 2026-08-11
- Date published: 2026-07-27
- Artifact: [lesson-08-coding-prediction-evaluator.md](</Users/gamlielibn/Documents/Grad School Prep/lesson-08-coding-prediction-evaluator.md>)
- Complete example: [lesson-08-transformation-example.py](</Users/gamlielibn/Documents/Grad School Prep/lesson-08-transformation-example.py>)
- Starter scaffold: [lesson-08-prediction-evaluator-starter.py](</Users/gamlielibn/Documents/Grad School Prep/lesson-08-prediction-evaluator-starter.py>)
- Dataset: [lesson-08-student-data.csv](</Users/gamlielibn/Documents/Grad School Prep/lesson-08-student-data.csv>)
- Completed submission: [lesson_8_csv_code.py](</Users/gamlielibn/Documents/Grad School Prep/lesson_8_csv_code.py>)
- Retired support artifacts: `lesson_08_student_pipeline_starter.py` and
  `test_lesson_08_student_pipeline.py`; do not direct the student to them unless
  scaffolding or tests are explicitly requested.
- Focus:
  - implement four explicit function contracts,
  - transform lists of dictionaries without mutating inputs,
  - validate parallel collections and preserve alignment,
  - build detailed evaluation rows around supplied MSE math,
  - find the worst prediction with an \(O(n)\) scan.

### Lesson 9 - From a Working Script to a Single-Pass CSV Pipeline

- Status: complete, confirmed by the student on 2026-08-26
- Date published: 2026-07-28
- Artifact: [lesson-09-single-pass-csv-pipelines.md](</Users/gamlielibn/Documents/Grad School Prep/lesson-09-single-pass-csv-pipelines.md>)
- Executable example: [lesson-09-streaming-example.py](</Users/gamlielibn/Documents/Grad School Prep/lesson-09-streaming-example.py>)
- Evidence used: [lesson_2_csv.py](</Users/gamlielibn/Documents/Grad School Prep/lesson_2_csv.py>)
- Updated evidence: completed [lesson_8_csv_code.py](</Users/gamlielibn/Documents/Grad School Prep/lesson_8_csv_code.py>)
- Demonstrated: `DictReader`, required-column and empty-data checks, integer
  conversion, aligned record dictionaries, mean calculation, two-pass analysis
  of retained records, a correct whole-record maximum scan, a complete returned
  report, and separate formatted presentation.
- Historical note: stronger row-context validation and a reflection were once
  requested, but they are retired as Lesson 9 completion gates after the
  student's explicit completion confirmation.

### Lesson 14 - Designing Pipeline State Before Writing the Loop

- Status: active reinforcement of Lesson 9
- Date published: 2026-08-17
- Artifact: [lesson-14-pipeline-state-and-invariants.md](</Users/gamlielibn/Documents/Grad School Prep/lesson-14-pipeline-state-and-invariants.md>)
- Executable example: [lesson-14-state-example.py](</Users/gamlielibn/Documents/Grad School Prep/lesson-14-state-example.py>)
- Current assignment remains `lesson_09_score_pipeline.py`; Lesson 14 adds a
  state-design method, not another submission.
- Focus: accumulator contracts, loop invariants, dependency-aware traversal,
  validation boundaries, and the time/space tradeoff of retaining records.

### Lesson 10 - NumPy Arrays and Boolean Masks

- Status: active by explicit student request on 2026-08-21
- Date published: 2026-07-29
- Artifact: [lesson-10-numpy-arrays-and-boolean-masks.md](</Users/gamlielibn/Documents/Grad School Prep/lesson-10-numpy-arrays-and-boolean-masks.md>)
- Executable example: [lesson-10-array-example.py](</Users/gamlielibn/Documents/Grad School Prep/lesson-10-array-example.py>)
- Evidence used: [lesson_3_numpy_intro.py](</Users/gamlielibn/Documents/Grad School Prep/lesson_3_numpy_intro.py>)
- Required submission:
  - `lesson_10_candidate_practice.py`;
  - `lesson_10_numpy_scores.py`;
  - valid terminal output;
  - `lesson-10-reflection.md` with malformed-input and zero-variance evidence.
- Focus:
  - inspect array metadata and reason about homogeneous dtypes;
  - replace scalar loops with elementwise operations and Boolean masks;
  - preserve name/score alignment with a shared mask;
  - standardize numeric values and handle zero variance;
  - connect feature scaling to distance and optimization behavior;
  - retain CSV parsing and validation as cumulative practice.

### Lesson 17 - Vectorized Transformations and Diagnostic Checks

- Status: active Wednesday reinforcement of Lesson 10
- Date published: 2026-08-26
- Artifact: [lesson-17-vectorized-transformations-and-diagnostic-checks.md](</Users/gamlielibn/Documents/Grad School Prep/lesson-17-vectorized-transformations-and-diagnostic-checks.md>)
- Executable example: [lesson-17-diagnostic-example.py](</Users/gamlielibn/Documents/Grad School Prep/lesson-17-diagnostic-example.py>)
- Current assignment remains `lesson_10_numpy_scores.py`; Lesson 17 adds a
  vectorization-and-diagnostics method, not another submission.
- Focus: scalar broadcasting, transformation verification with `np.isclose`,
  aligned shape contracts, preprocessing behavior, and linear-pass complexity.

### Lesson 18 - From a Working NumPy Script to a Reusable Pipeline

- Status: active Monday reinforcement of Lesson 10
- Date published: 2026-08-31
- Artifact: [lesson-18-array-pipeline-boundaries.md](</Users/gamlielibn/Documents/Grad School Prep/lesson-18-array-pipeline-boundaries.md>)
- Executable example: [lesson-18-boundary-example.py](</Users/gamlielibn/Documents/Grad School Prep/lesson-18-boundary-example.py>)
- Current assignment remains `lesson_10_numpy_scores.py`; Lesson 18 adds
  function contracts and executable invariants, not another submission.
- Focus: loading/analysis/presentation separation, structured reports, shape
  and floating-point checks, contextual conversion errors, and pipeline reuse.

### Lesson 11 - 2-D NumPy Arrays, Axes, and `argmax`

- Status: complete by student-requested advancement on 2026-09-13
- Date published: 2026-07-30
- Artifact: [lesson-11-2d-arrays-axes-and-argmax.md](</Users/gamlielibn/Documents/Grad School Prep/lesson-11-2d-arrays-axes-and-argmax.md>)
- Executable example: [lesson-11-axis-example.py](</Users/gamlielibn/Documents/Grad School Prep/lesson-11-axis-example.py>)
- Evidence used:
  - [lesson_4_numpy.py](</Users/gamlielibn/Documents/Grad School Prep/lesson_4_numpy.py>)
  - [lesson_3_numpy_intro.py](</Users/gamlielibn/Documents/Grad School Prep/lesson_3_numpy_intro.py>)
- Required submission:
  - `lesson_11_exam_matrix.py`;
  - valid terminal output;
  - `lesson-11-reflection.md` with malformed-input evidence.
- Focus:
  - interpret 2-D rows, columns, shape, and axes;
  - compute row-wise and column-wise statistics;
  - use `argmax` to preserve identity during an extreme-value scan;
  - apply a shared row mask to names and score rows;
  - standardize columns and reject zero-variance features.

### Lesson 12 - From NumPy Matrices to pandas DataFrames

- Status: active by explicit student request on 2026-09-13
- Date published: 2026-08-01
- Artifact: [lesson-12-functions-validation-and-axis-reductions.md](</Users/gamlielibn/Documents/Grad School Prep/lesson-12-functions-validation-and-axis-reductions.md>)
- Executable example: [lesson-12-reliable-array-example.py](</Users/gamlielibn/Documents/Grad School Prep/lesson-12-reliable-array-example.py>)
- Focus:
  - distinguish DataFrames from Series;
  - select labeled columns and filter complete rows;
  - add derived student means and performance bands;
  - preserve row identity during maximum lookup;
  - validate tabular schemas, values, and uniqueness;
  - aggregate performance groups.
- Current assignment: create `lesson_12_pandas_exam_report.py` from the
  behavioral specification without an initial scaffold or supplied tests.

### Lesson 13 - Schema-Driven CSV Parsing and Residual Bias

- Status: completed by reviewed core implementation and explicit
  student-requested advancement on 2026-11-21
- Date published: 2026-08-02
- Artifact: [lesson-13-schema-driven-csv-and-residual-bias.md](</Users/gamlielibn/Documents/Grad School Prep/lesson-13-schema-driven-csv-and-residual-bias.md>)
- Executable example: [lesson-13-schema-example.py](</Users/gamlielibn/Documents/Grad School Prep/lesson-13-schema-example.py>)
- Evidence used: `lesson_8_csv_code.py` and the unchanged Lesson 12 artifacts.
- Focus:
  - represent field contracts with a parser-function dictionary;
  - parse header-named records and validate them with useful context;
  - finish the fixed linear-prediction evaluator without a supplied solution;
  - interpret residual sign and mean residual alongside MSE;
  - use a linear maximum scan instead of sorting.
- Recommended next lesson: review the submitted NumPy program first. Advance to
  two-dimensional arrays and axes only if masking, alignment, decomposition,
  and edge-case handling are sound; otherwise reinforce those specific gaps.
- Focus:
  - refactor repeated top-level CSV work into a cohesive program,
  - use header-based records and deliberate validation,
  - compute several summaries with a single traversal,
  - derive running count/sum updates,
  - connect trustworthy parsing to ML feature-label alignment,
  - analyze a one-pass maximum scan.

## Required submission before advancement

- No remaining score-analyzer or test-runner submission is required.
- Submit `lesson_09_score_pipeline.py`, its valid terminal report, one malformed
  input run, and `lesson-09-reflection.md`.
- Preserve the unfinished Lesson 8 pipeline specification for later cumulative
  reuse; Lesson 9 is the calibrated core-Python step supported by the newest
  completed CSV artifact.

## Observed misconceptions or weak areas

- The former import-shadowing problem has been repaired.
- The current top-level test functions are valid for pytest, but the required `unittest` runner reports zero tests.
- The test file still lacks exception checks, pairwise-oracle cases, a collection audit, and the minimum required breadth.
- Evidence gaps remain around testing, mathematical explanation, and explicit complexity reasoning.
- The current variance implementation uses `sum()` and a list comprehension despite Lesson 1's request for explicit manual computation; review intent after tests are submitted rather than treating this as failure automatically.

## Recommended next lesson

- If Lesson 9 is correct and appropriately challenging, introduce NumPy arrays
  by reproducing the same score transformations with one new library layer.
- If it is difficult, review its function boundaries and validation path before
  adding a library.
- If it is too easy, extend the same pipeline with grouping and tests before
  NumPy.
- After core Python transformations are demonstrated, use this progression:
  NumPy arrays and vectorized transformations; Pandas selection, filtering, and
  grouped aggregation; then scikit-learn dataset splitting, fitting, prediction,
  and evaluation. Do not introduce multiple stages in the same first exposure.
- Review the Lesson 11 submission before introducing Pandas. Advance only if
  the output demonstrates correct axis selection, alignment, and column-wise
  standardization; otherwise reinforce the specific failed operation.

## Next-run guidance

- Continue whole-record candidate scans across the next several lessons using
  varied tasks such as minimum loss, maximum residual, closest value, or worst
  validation case. Require the candidate to remain a complete record while one
  numeric field drives comparison; do not supply the completed loop initially.
- The student explicitly requested that the August 18 assignment revisit the
  difficult Lesson 9 pattern: traverse a list of dictionaries, access fields
  on one record, and maintain the whole best record as a maximum/minimum
  candidate. Use a new dataset/context and do not pre-supply the completed scan.
- The finals-week hold is authoritative. Do not publish Lesson 14, a Monday
  plan, a review day, or any substitute assignment until the student explicitly
  asks to resume.
- A scheduled run during the hold should normally make no project changes. It
  may report that the curriculum is still paused; review new student artifacts
  only if they actually appear.
- Inspect this log first.
- Lesson 12 has now been published from the latest artifact review. Do not
  introduce Pandas until its focused NumPy acceptance evidence is present.
- Do not resume the analyzer verification sequence merely because its artifacts are incomplete.
- Inspect for the Lesson 9 program, valid output, malformed-input output, and
  reflection.
- Use the recorded implementation time and difficulty to choose refactoring
  review, a grouping extension, or the first NumPy lesson.
- Do not use a lengthy derivation as the central lesson activity or advancement gate.
- On Fridays, default to catch-up, review, or schedule maintenance rather than publishing a brand-new lesson unless the project state clearly warrants it.
- Inspect for `lesson_11_exam_matrix.py`, valid output, malformed-input
  evidence, and `lesson-11-reflection.md`. Use the recorded difficulty to
  decide between an axes review and a first Pandas selection lesson.
- Treat `lesson_4_numpy_asgn.py` as the student's partial Lesson 11 submission
  even though its filename differs from the requested name. Do not require a
  needless rename before reviewing the code.
- Check whether the stray `-` in `lesson_3_numpy_intro.py` was removed.
- In the partial exam assignment, check specifically for `mean(axis=0)`,
  `mean(axis=1)`, `argmax`, column standardization, at least three meaningful
  functions, and one demonstrated malformed-input failure. Introduce Pandas
  only when those core operations are sound.
- Inspect for `lesson-12-reflection.md`, a clean compile of the two named
  student files, and explicit valid/malformed runs. If these are sound, the
  next lesson may introduce Pandas selection; otherwise reinforce only the
  remaining failed acceptance criterion.
- Inspect `lesson_8_csv_code.py` for three function boundaries, schema lookup,
  decimal-hour parsing, contextual malformed-input behavior, and the Lesson 13
  acceptance values. Inspect `lesson-13-reflection.md` before treating reliable
  core-Python CSV evaluation as evidenced.
