input = open("input.txt").read().split("\n")
barcode = "".join(input)

def part1(input):
  total = 0
  for barcode in input:
    n = get_n_instructions(barcode)
    total += n
  
  return total

def get_n_instructions(barcode):
  cache = {}
  
  def make_key(barcode):
    uniq = {}
    count = 0
    key = ""
    for char in barcode:
      if char == "?":
        key += "?"
        continue
      
      if not char in uniq:
        uniq[char] = str(count)
        count += 1

      key += uniq[char]
      
  def f(barcode):
    key = make_key(barcode)
    
    if key in cache:
      print("test")
      return cache[key]
    
    values = set(barcode)
    
    if not "?" in values:
      l = len(barcode)
      for i in range(1, l+1):
        repeats = l // i
        overflow = l % i
        instructions = barcode[:i] 
        output = instructions * repeats + instructions[:overflow]
        
        if output == barcode:
          cache[key] = i
          return i
    
    values.remove("?")
    
    n = len(values)
    if n <= 1:
      cache[key] = 1
      return 1
    
    indices = {}
    indices_mod_n = {}
    chars_mod_n = {}
    for i, char in enumerate(barcode):
      if char == "?": 
        continue
      
      if not char in indices:
        indices[char] = set([i])
        indices_mod_n[char] = set([i % n])
        continue
      
      key = f"{i % n}"
      if not key in chars_mod_n:
        chars_mod_n[key] = set([char])
      
      indices[char].add(i)
      indices_mod_n[char].add(i % n)
      chars_mod_n[key].add(char)
    
    combined = set()
    unique_mod_n = True
    for s in indices_mod_n.values():
      if len(s) > 1:
        unique_mod_n = False
      combined = combined.union(s)
    
    if unique_mod_n and len(combined) == n:
      cache[key] = n
      return n
    
    instructions = get_instructions(barcode)
    cache[key] = len(instructions)
    return len(instructions)
  
  return f(barcode)


def get_instructions(barcode):
  uniq_chars = set(barcode)
  uniq_chars.discard("?")
  
  final_instructions = barcode + "-"
  
  start = barcode[:barcode.find("?")]
  if len(start) != len(set(start)):
    start = barcode[0]
    
  stack = [start]
  while len(stack) > 0:
    instructions = stack.pop(0)
      
    if len(instructions) >= len(final_instructions):
      continue
      
    for value in uniq_chars:
      stack.append(instructions + value)
    
    if instructions == "":
      continue
    
    diff = get_diff(instructions, barcode)
    if len(diff) == 1 and "?" in diff:
      final_instructions = instructions
  
  return final_instructions
      

def get_diff(instructions, barcode):
  i = len(instructions)
  l = len(barcode)
  repeats = l // i
  overflow = l % i
  
  output = instructions * repeats + instructions[:overflow]
  diff = set()
  for i, char in enumerate(output):
    if char == barcode[i]:
      continue
    
    diff.add(barcode[i])
  
  return diff

#MY PART 1 solution is mess, its really bad. Takes so long. It works though.
#But to do part 2 I need to change all of it
#To be honest this one seems crazy hard so I'm going to come back to it when I don't have deadlines over my head
# print(part1(input))

def part2(barcode):
  chars = set(barcode)
  n = len(chars)
  
  indices = {}
  for i, char in enumerate(barcode):
    if char == "?": 
      continue
    
    if not char in indices:
      indices[char] = set([i])
      continue
    
    indices[char].add(i)
    
  print(indices)
  return 0
 
print(part2(barcode)) 