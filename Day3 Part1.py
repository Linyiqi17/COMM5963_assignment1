with open('input/Day3.txt', 'r', encoding='utf-8') as file_object:
    instructions = file_object.read().strip()
x, y = 0, 0
visited_houses = {(x, y)}

for cmd in instructions:
    if cmd == '^':
        y += 1
    elif cmd == 'v':
        y -= 1
    elif cmd == '>':
        x += 1
    elif cmd == '<':
        x -= 1
    visited_houses.add((x, y))

print(f"{len(visited_houses)}")