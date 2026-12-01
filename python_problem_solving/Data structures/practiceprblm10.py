marks = [35, 72, 28, 90, 40, 15]
passed = 0
failed = 0
for m in marks:
    if m>=40:
        passed = passed + 1
    else:
        failed = failed + 1
print("Passed: ", passed)
print("Failed: ", failed)