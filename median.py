def median(items):
    if len(items) == 0:
        return None
    return sorted(items)[len(items) // 2]
