from finance import validate_inputs

test_cases = [
    (10000, 8, 5, 1),
    (-10000, 8, 5, 1),
    (10000, 8, -5, 1),
    (10000, 8, 5, 0),
    (10000, -110, 5, 1)
]

for case in test_cases:
    try:
        validate_inputs(*case)
        print(f"{case}: Valid")
    except ValueError as error:
        print(f"{case}: Invalid - {error}")