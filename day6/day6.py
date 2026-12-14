input = open("input.txt").read().split("\n")

def parse(input):
  adjList = {}
  for line in input:
    [light, connectionsString] = line.split("-")
    connections = connectionsString.split(",")
    
    if not light in adjList:
      adjList[light] = set() 
    
    for c in connections:
      if not c in adjList:
        adjList[c] = set()
      
      adjList[c].add(light)
      adjList[light].add(c)
  
  return adjList

def part1(input):
  adjList = parse(input)
  
  isCorner = lambda light: len(adjList[light]) == 2
  isEdge = lambda light: len(adjList[light]) == 3
  
  lights = list(adjList.keys())
  corners = set(filter(isCorner, lights))
  edges = set(filter(isEdge, lights))
  
  side_length = len(edges) // 4 + 2 # Must be odd since there is a center
  
  starting_corner = list(corners)[0]
  
  used = set([starting_corner])
  grid = [[starting_corner]]
  current_edge = starting_corner
  
  #builds top row
  for _ in range(1, side_length):
    next_edge_set = adjList[current_edge].intersection(edges.union(corners)) - used
    next_edge = list(next_edge_set)[0]
    grid[0].append(next_edge)
    used.add(next_edge)
    current_edge = next_edge
    
  #builds first column
  current_edge = starting_corner
  for _ in range(1, side_length):
    next_edge_set = adjList[current_edge].intersection(edges.union(corners)) - used
    next_edge = list(next_edge_set)[0]
    grid.append([next_edge])
    used.add(next_edge)
    current_edge = next_edge
  
  #fill out grid
  for row in range(1, side_length):
    for col in range(1, side_length):
      light_above = grid[row - 1][col]
      light_before = grid[row][col-1]
      
      next_light_set = adjList[light_above].intersection(adjList[light_before]) - used
      if len(next_light_set) != 1:
        for row in grid:
          print(row)
        
        print(f"row: {row}, col: {col}, next: {next_light_set}")
        raise Exception("I fucked up")
      
      next_light = list(next_light_set)[0]
      grid[row].append(next_light)
      used.add(next_light)
      
  return grid[side_length // 2][side_length // 2]

print(part1(input))