from analyze import identify_queue_behavior

before = ["A", "B", "C"]
new_request = "D"

print("Test 1:")
print(identify_queue_behavior(
    before, ["A", "B", "C"], new_request
))

print("Test 2:")
print(identify_queue_behavior(
    before, ["B", "C", "D"], new_request
))

print("Test 3:")
print(identify_queue_behavior(
    before, ["A", "C", "D"], new_request
))