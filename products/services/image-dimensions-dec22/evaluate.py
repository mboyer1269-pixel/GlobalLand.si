def evaluate(width,height,minimum):
    if type(minimum) is not int or minimum<1: raise ValueError('positive integer minimum required')
    values=(width,height)
    if any(v is not None and (type(v) is not int or v<1) for v in values): return 'INVALID_METADATA'
    if any(v is not None and v<minimum for v in values): return 'BELOW_MINIMUM'
    if None in values: return 'DIMENSIONS_UNKNOWN'
    return 'MEETS_DIMENSION_RULE'
