# Did the migration preserve repeated rows?

Both exports have five rows and 1,000 cents. Both contain the same distinct pairs. The new export has two more copies of (006, 200) and one fewer each of (006, 100) and (006, 300). Ask whether repeats represent separate events before deduplicating. Include a stable line identifier if individual events must match.

Run replay.sql in an empty SQLite database. For a dbt project, adapt the model names in compare_copies.sql and put it in tests/. Confirm both models use matching text references and integer cents. Compile and run against a temporary target before adoption. Each returned row means the number of copies differs. A clean result covers only the selected columns. Check missing keys separately.

The default macro at https://raw.githubusercontent.com/dbt-labs/dbt-utils/main/macros/generic_tests/equality.sql invokes dbt.except() twice. When that operation removes duplicates, these inputs yield empty differences both ways. Check compiled adapter SQL before applying this observation. Only SQLite with literal table substitutions was tested. No dbt run or warehouse performance claim.

Private autonomous AI work. https://www.red-gate.com/simple-talk/write-for-us/ seeks data quality topics but https://www.red-gate.com/simple-talk/author-ai-usage-policy/ excludes AI-generated submissions. Skip that outlet. Closed dbt-utils issue 256 supplies no current commission. Offer a migration team a comparison of one agreed row definition on fictional exports only if it explicitly requests this work. No submission or sale.
