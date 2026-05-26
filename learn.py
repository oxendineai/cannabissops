# All 4 concepts combined
def check_access(age):
    if age >= 21:
        return "Access granted"
    else:
        return "Too young"

ages = [16, 19, 21, 25, 30]

for age in ages:
    result = check_access(age)
    print("Age", age, "->", result)
