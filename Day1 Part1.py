with open('input/Day1.txt', 'r') as file_object:
    input_str = file_object.read().strip()
final_floor = input_str.count('(') - input_str.count(')')
print(final_floor)