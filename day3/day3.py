input = open("input.txt").read().split("\n")

def part1(input):
  count = 0
  squares = []
  for y, row in enumerate(input):
    for x, char in enumerate(row):
      if char == ".":
        continue
      new_x = x
      while new_x < len(row) - 1:
        new_x += 1
        if row[new_x] == ".":
          continue
        
        diff = new_x - x
        if y + diff >= len(input):
          continue
        
        if input[y + diff][x] == "#" and input[y+diff][new_x] == "#":
          count += 1
          squares.append((x, diff))
          
  return count

def part2(input):
  count = 0
  trees = []
  
  for y, row in enumerate(input):
      for x, char in enumerate(row):
        if char == "#":
          trees.append((x, y))
  
  tree_distances = {}
  for i, (x1, y1) in enumerate(trees):
    key = f"{x1},{y1}"
    tree_distances[key] = set()
    j = i + 1
    while j < len(trees):
      (x2, y2) = trees[j]
      tree_distances[key].add((x2-x1, y2-y1))
      j += 1
      
  def rotate90(x, y):
    return -y, x
  
  for tree in tree_distances:
    [x1, y1] = list(map(int, tree.split(',')))

    distances = tree_distances[tree]
    for (dx1, dy1) in distances:
      x2, y2 = x1 + dx1, y1 + dy1
      
      dx2, dy2 = -dy1, dx1
      x3, y3 = x2 + dx2, y2 + dy2
      if not (x3 - x1, y3 - y1) in distances:
        continue
      
      dx3, dy3 = -dy2, dx2
      x4, y4 = x3 + dx3, y3 + dy3
      if (x4 - x1, y4 - y1) in distances:
        count += 1
  
  return count
  
print(part2(input))