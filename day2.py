def load_data():
  data = [ d.strip().split(' ') for d in open('aoc2021/day2-input.txt').readlines() ]
  data = [ [d[0], int(d[1])] for d in data ]
  return data

def part1():
  data = load_data()

  x, y = 0, 0 # forward, down
  for row in data:
    if row[0] == 'forward': x += row[1]
    elif row[0] == 'down': y += row[1]
    elif row[0] == 'up': y -= row[1]

  print(f"Forward: {x}, Down: {y}, Total: {x * y}")

def part2():
  data = load_data()

  x, y, aim = 0, 0, 0 # forward, down, aim
  for row in data:
    if row[0] == 'forward':
      x += row[1]
      y += row[1] * aim
    elif row[0] == 'down':
      aim += row[1]
    elif row[0] == 'up':
      aim -= row[1]

  print(f"Forward: {x}, Down: {y}, Total: {x * y}")
