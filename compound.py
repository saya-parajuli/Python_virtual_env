def compound_interest(p, r, t):
    ci = p * (pow((1 + r / 100), t))
    return ci
    