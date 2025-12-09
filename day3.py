def load_data():
  data = [ d.strip() for d in open('aoc2021/day3-input.txt').readlines() ]
  return data

def part1():
  data = load_data()

  bit_counts = [ int(d) for d in data[0] ] # ony count the ones
  row_count_halved = len(data) / 2

  for row in data[1:]:
    for i, v in enumerate(row):
      bit_counts[i] += int(v)

  # Calculate gamma value
  gamma = ''
  for c in bit_counts:
    if c > row_count_halved:
      gamma += '1'
    else:
      gamma += '0'

  print(len(data))
  print(bit_counts)
  print(f"gamma: {gamma}")

  # Calculate gamma value
  epsilon = ''
  for c in bit_counts:
    if c < row_count_halved:
      epsilon += '1'
    else:
      epsilon += '0'

  print(f"epsilon: {epsilon}")
  print(f"Power consumption: {int(gamma,2) * int(epsilon,2)}")

def part2():
  data = load_data()
  
  keep = data
  for col in range(len(data[0])):
    ones, zeros = [], []
    for row in keep:
      if row[col] == '1': ones.append(row)
      else: zeros.append(row)
    print(f"ones: {ones}, zeros: {zeros}")
    if len(ones) >= len(zeros):
      keep = ones.copy()
    else:
      keep = zeros.copy()

  oxy = int(keep[0],2)
  print(f"oxy: {keep[0]}, {oxy}")

  keep = data
  for col in range(len(data[0])):
    ones, zeros = [], []
    for row in keep:
      if row[col] == '1': ones.append(row)
      else: zeros.append(row)
    if len(ones) < len(zeros):
      keep = ones.copy()
    else:
      keep = zeros.copy()
    print(f"ones: {ones}, zeros: {zeros}, keep: {keep}")
    if len(keep) == 1: break

  co2 = int(keep[0],2)
  print(f"co2: {keep[0]}, {co2}")
  print(f"Total: {oxy * co2}")
