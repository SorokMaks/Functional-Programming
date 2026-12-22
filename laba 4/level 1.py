filter_by = lambda key: lambda value: lambda items: list(filter(
    lambda record: key in record and record[key] == value,
    items,
))
