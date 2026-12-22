def search_co2(data, target, matched=None):

    if matched is None:
        matched = []

    if not data:
        return matched

    head = data[0]
    if head.get("co2") == target:
        matched.append(head)

    return search_co2(data[1:], target, matched)