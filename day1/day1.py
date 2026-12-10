input = open("input.txt").read().split("\n")

def get_id_counts(input):
  id_counts = {}
  for id in input:
    if not id in id_counts:
      id_counts[id] = 1
      continue
    
    id_counts[id] += 1
    
  return id_counts

def part1(input):
  id_counts = get_id_counts(input)
    
  m = 0
  m_id = 0
  m2 = 0
  m2_id = 0
  m3 = 0
  m3_id = 0

  for id in id_counts:
    count = id_counts[id]
    if count >= m:
      m3 = m2
      m3_id = m2_id
      m2 = m
      m2_id = m_id
      m = count
      m_id = id
    elif count >= m2:
      m3 = m2
      m3_id = m2_id
      m2 = count
      m2_id = id
    elif count >= m3:
      m3 = count
      m3_id = id
  
  return int(m_id) * int(m2_id) * int(m3_id)

def part2(input):
  id_counts = get_id_counts(input)
  
  l = len(input)
  
  m = l
  m_id = 0
  m2 = l
  m2_id = 0
  m3 = l
  m3_id = 0

  for id in id_counts:
    count = id_counts[id]
    if count <= m:
      m3 = m2
      m3_id = m2_id
      m2 = m
      m2_id = m_id
      m = count
      m_id = id
    elif count <= m2:
      m3 = m2
      m3_id = m2_id
      m2 = count
      m2_id = id
    elif count <= m3:
      m3 = count
      m3_id = id
  
  return int(m_id) * int(m2_id) * int(m3_id)

print(part2(input))
