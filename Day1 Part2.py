with open('input/Day1.txt', 'r') as file_object:
    input_str = file_object.read().strip()

floor = 0
position = 0

for char in input_str:
    position += 1
    if char == '(':
        floor += 1
    elif char == ')':
        floor -= 1
    if floor == -1:
        print(f"{position}")
        break