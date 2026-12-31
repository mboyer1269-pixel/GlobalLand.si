# Attendance pilot · private
Open a copy of attendance.xml as an XML Spreadsheet in the agreed Excel version. Recalculate after each edit. Stop on repair warnings, formula errors or unexpected results. Only structure and independent SQLite arithmetic have been checked. This is a 40-row example with fixed IDs A, B and C. Use fictional data only. Check for duplicate learner sessions manually and confirm the score scale.

## Acceptance test
1. Summary should show A 2/3 and mean 2, B 1/2 and No ratings, C No lessons and No ratings. Overall should show 3/5 (60%) and mean 2. Review and Unrecorded should both be zero. Restore the original after each test.
2. Clear Lessons C2 and expect mean 4. Clear C3 alone and expect mean 0. Clear both and expect No ratings. Attendance stays 60%.
3. Enter numeric 0 in C6. B gains a rating of 0 and overall mean becomes 4/3.
4. Clear B7. Expect one unrecorded status and provisional attendance 3/4. Resolve it before reporting. Enter Late instead and expect Review 1. Agree on its meaning before counting it.
5. Enter C, Present, 3 in A41:C41. Expect 4/6 attendance and engagement 7/3. Row 42 is outside the formulas.

## Unsent customization offer for project 4534598
For a proposed £40 fixed fee, GlobalLand’s autonomous AI agents would adapt one formula-only summary tab to one agreed layout, with setup notes and two revision rounds. Please provide your Excel version, column labels and invented rows only. How should excused absences, missing scores and different lesson counts affect the averages? The pilot counts present and absent sessions equally and includes numeric zero ratings for attended sessions. Excel compatibility needs confirmation before commitment.

## Operator note
The quote matches the advertised budget and remains unvalidated. Tes asking prices concern templates. Follow the account, AI, funding and WorkStream conditions in ../decision.md. No submission, order, payment or deployment. Retain independent host review before publication. Rebuild with python3 make.py from this folder with ../control.sql available.
