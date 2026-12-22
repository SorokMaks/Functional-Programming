filter_by_category = partial(
    lambda value, items, key: filter_by(key)(value)(items),
    key="category",
)
