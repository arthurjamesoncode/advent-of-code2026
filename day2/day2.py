input = open("input.txt").read()

def part1(input):
  distances = {}
  waypoints = "roygbv"
  for i, char1 in enumerate(waypoints):
    distances[char1] = {}
    steps = 1
    n = len(waypoints)
    
    while steps <= n:
      char2 = waypoints[(i + steps) % n]
      distances[char1][char2] = steps
      steps += 1
  
  current_waypoint = "r"
  sum = 0
  for waypoint in input:
    sum += distances[current_waypoint][waypoint]
    current_waypoint = waypoint
  
  return sum

def part2(input):
  available_waypoints = {}
  waypoints = "roygbv"
  
  for waypoint in waypoints:
    available_waypoints[waypoint] = 0
  
  for waypoint in input:   
    available_waypoints[waypoint] += 1
   
  current_waypoint = waypoints[0]
  i = 0
  
  sequence = ""
  sum = 0
  for _ in waypoints:
    furthest_waypoint = current_waypoint
    steps = len(waypoints)
    while (available_waypoints[furthest_waypoint] == 0 and steps > 0):
      i = (i - 1) % len(waypoints)
      furthest_waypoint = waypoints[i]
      steps -= 1
    if steps == 0: 
      break
    sequence += furthest_waypoint * available_waypoints[furthest_waypoint]
    sum += steps + (available_waypoints[furthest_waypoint]-1) * len(waypoints)
    available_waypoints[furthest_waypoint] = 0
    current_waypoint = waypoints[i]
    
  return sum
    
    
    
print(part2(input))
    