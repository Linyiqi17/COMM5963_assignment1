with open('input/Day3.txt', 'r', encoding='utf-8') as file_object:
    instructions = file_object.read().strip()

sx, sy = 0, 0
rx, ry = 0, 0
visited = {(sx, sy)}

for i, cmd in enumerate(instructions):
    if i % 2 == 0:
        if cmd == '^':
            sy += 1
        elif cmd == 'v':
            sy -= 1
        elif cmd == '>':
            sx += 1
        elif cmd == '<':
            sx -= 1
        visited.add((sx, sy))
    else:
        if cmd == '^':
            ry += 1
        elif cmd == 'v':
            ry -= 1
        elif cmd == '>':
            rx += 1
        elif cmd == '<':
            rx -= 1
        visited.add((rx, ry))

print(f"{len(visited)}")