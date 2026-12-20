def assess(report, expected):
    # Compare the complete final result for one all-statements run.
    if not isinstance(report, dict) or report.get('status') != 'OK':
        return 'EXECUTION_UNCONFIRMED'
    runs = report.get('runs')
    if not isinstance(runs, dict) or not isinstance(runs.get('all_statements'), dict):
        return 'EXECUTION_UNCONFIRMED'
    run = runs['all_statements']
    if any(k not in run or run[k] is not None for k in ('error', 'unexecuted_tail')) or run.get('denied') != [] or run.get('close_rc') != 0 or run.get('open_statements_after_run') is not False:
        return 'EXECUTION_UNCONFIRMED'
    statements = run.get('statements')
    if not isinstance(statements, list) or not statements:
        return 'EXECUTION_UNCONFIRMED'
    if any(not isinstance(s, dict) or s.get('executed') is not True or s.get('step_rc') != 101 or s.get('finalize_rc') != 0 for s in statements):
        return 'EXECUTION_UNCONFIRMED'
    last = statements[-1]
    rows, count = last.get('rows'), last.get('row_count')
    if type(count) is not int or count < 0 or not isinstance(rows, list) or type(last.get('columns')) is not int or last['columns'] < 1 or len(rows) > count:
        return 'INVALID_RESULT'
    if len(rows) < count:
        return 'TRUNCATED_RESULT'
    for table in (rows, expected):
        if not isinstance(table, list) or any(not isinstance(row, list) or len(row) != last['columns'] or any(v is not None and not isinstance(v, str) for v in row) for row in table):
            return 'INVALID_RESULT'
    return 'COMPLETE_MATCH' if rows == expected else 'COMPLETE_MISMATCH'
