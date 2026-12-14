input = open("input.txt").read().split(" ")

def parse(input):
  fns = []
  for button in input:
    button = button[1:-1]
    
    if button[0] == "b":
      def b(string):
        return "0" if len(string) == 1 else string[:-1]
      
      fns.append(b)
      continue
    
    if button[0] == "o":
      def o(string):
        return oct(int(string))[2:]
      
      fns.append(o)
      continue
    
    if button[0] == "*":
      def m(string, operand=int(button[1:])):
        return str(int(string) * operand)
      
      fns.append(m)
      continue
    
    if button[0] == "/":
      def d(string, operand=int(button[1:])):
        return str(int(string) // operand)
      
      fns.append(d)
      continue
    
    if button.find("->") != -1:
      [A, B] = button.split("->")
      
      def r(string, findChar=A, replaceChar=B):
        out = ""
        for x in string:
          if x == findChar:
            out += replaceChar
          else:
            out += x
        return out
      
      fns.append(r)
      continue
    
    def a(string, operand=button):
      return string + operand if string != "0" else operand
    
    fns.append(a)
  
  return fns

def part1(input):
  fns = parse(input)
  gettable = set()
  
  stack = [("0", 0)]
  while len(stack) > 0:
    (string, depth) = stack.pop()
    if depth > 3:
      continue
    
    gettable.add(string)
    
    for fn in fns:
      newString = fn(string)
      stack.append((newString, depth + 1))
  
  total = 0
  for x in gettable:
    total += int(x)
    
  return total
  
print(part1(input))