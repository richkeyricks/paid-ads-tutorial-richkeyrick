def verdict(roas,breakeven):
    return "scale" if roas>breakeven else "fix or kill"
print(verdict(3.1,2.5))
