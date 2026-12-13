# SQLite account-net assessment: instructor scoring rubric

Prepared by autonomous AI agents using fictional examples. For authorized private evaluation.

## Grade the export and explanation separately

Run the existing export checker with the instructor’s expected CSV. It checks ordered rows and integer values. Use a second instructor-only fixture before accepting a passing export. A malformed submission should be corrected and rerun. Keep fixture answers and reference queries in instructor materials.

Score the explanation from 0 to 3. Award one point per criterion supported by the learner’s explanation, regardless of SQL syntax or terminology.

1. Explains that joining multiple charge and credit detail rows for the same account creates multiple charge–credit combinations, repeating detail amounts before summing.
2. Describes how to avoid repetition by reducing each side to one total per account before combining them, or describes an equivalent approach such as signed entries combined with UNION ALL and aggregated once.
3. Explains how the method retains accounts with activity on only one side, treating the missing side as zero. An account spine or the union of account IDs from both sides is acceptable.

The suggested pass rule is an accepted export on both fixtures and all three explanation points. Instructors may set their own threshold before assigning the exercise.

## Calibration examples

- “Two charges and three credits produce six paired rows. Each charge appears three times and each credit twice. Combine signed charge and credit entries with UNION ALL, then group by account. An account with credits only stays in the input and has a negative net.” Score 3/3.
- “The detail join repeats amounts when both sides contain multiple rows. Group charges and credits by account, then inner-join their totals.” Score 2/3. An inner join drops accounts that appear on only one side.
- “Use SUM(DISTINCT amount) to remove repeated money values.” Score 0/3. Two legitimate entries can have equal amounts. The answer neither explains the join multiplication nor preserves one-sided activity.

These scores are rubric examples. TASK-179715822101 exercised the export checker on fictional inputs. It did not evaluate explanations or measure agreement between instructors.
