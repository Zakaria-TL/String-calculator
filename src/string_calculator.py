def add(n : str )->int:
    if n is None:
        return 0
    s = n.strip()
    if s == '':
        return 0
    parts = [p.strip() for p in s.split(',') if p.strip !='']
    if len(parts) == 0:
        return 0
    if len(parts) > 2:
        raise ValueError("Only Two Numbers")
    n = [int(p) for p in parts]
    return sum(n)