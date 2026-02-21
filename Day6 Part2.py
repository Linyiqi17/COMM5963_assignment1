with open('input/Day6.txt', 'r', encoding='utf-8') as file_object:
    instruction = file_object.read()

lights = [[0 for _ in range(1000)] for _ in range(1000)]

lines = [line.strip() for line in instruction.split('\n') if line.strip()]

for line in lines:
    parts = line.split()
    if parts[0] == 'turn':
        action = parts[1]
        x1, y1 = map(int, parts[2].split(','))
        x2, y2 = map(int, parts[4].split(','))
    else:
        action = 'toggle'
        x1, y1 = map(int, parts[1].split(','))
        x2, y2 = map(int, parts[3].split(','))

    for y in range(y1, y2 + 1):
        for x in range(x1, x2 + 1):
            if action == 'on':
                lights[y][x] += 1
            elif action == 'off':
                lights[y][x] = max(0, lights[y][x] - 1)
            elif action == 'toggle':
                lights[y][x] += 2

total_brightness = sum(sum(row) for row in lights)
print(f"{total_brightness}")