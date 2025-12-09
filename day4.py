def load_data():
  data = [ d.strip() for d in open('aoc2021/day4-input.txt').readlines() ]
  return data

def part1():
  data = load_data()

  called_numbers = data[0].split(',')
  print(f"called_numbers: {called_numbers}")

  boards = []
  board = []
  for row in data[2:]:
    print(f"row: {row}")
    if len(row) == 0:
      print(f"board: {board}")
      boards.append(board)
      board = []
      next
    else:
      row = [ r for r in row.split(' ') if r.strip() != '' ]
      board.append(row)

  print(boards)

  for n in called_numbers:
    # how am I going to mark the numbers on the boards when they are called? Make it a hash with true or false attached?
    for b in boards:
      mark_board(b, n)
    check_for_winners(boards)

def mark_board(b, n):
    
    for r in b:
      r = [ d+'*' for d in r if d == n ]

def check_for_winners(boards):
  pass
