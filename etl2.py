def clean_data(data):
    cleaned = []

    for item in data:
        if item is not None:
            cleaned.append(item)

    return cleaned


if _name_ == "_main_":
    raw_data = [1, 2, None, 4]
    final_data = clean_data(raw_data)
    print(final_data)