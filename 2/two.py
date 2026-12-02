# Calculate budget for each color
colors = ("r", "o", "y", "g", "b", "v")
total_colors = len(colors)

def calculate_budget(line: str):
  budget: dict[str, int] = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
  for char in line:
    budget[char] = budget[char] + 1

  return budget

def calculate_desired(current: str):
  return colors[(colors.index(current) - 1) % total_colors]


path_traveled = 0

current_char = "r"

def get_length(current_index, next_index):
  path_traveled = 0
  if (next_index <= current_index):
    path_traveled = path_traveled + len(colors) - current_index + next_index
  else:
    path_traveled = path_traveled + next_index - current_index

  return path_traveled

def get_previous_color(color: str):
  index = colors.index(color)
  prev = (index - 1) % total_colors
  return prev

run = True


# Assume one single line
with open("data.txt", "r", encoding="utf-8") as file:
  for line in file:
    budget = calculate_budget(line)

    def get_next_distance(current: str, desired: str):
      if (budget.get(desired) > 0):
        budget[desired] = budget[desired] - 1
        return (get_length(colors.index(current), colors.index(desired)), desired)
      else:
        print("current: ", current)
        return get_next_distance(current, get_previous_color(desired))
      
    while run:
      desired = calculate_desired(current_char)  
      next_length = get_next_distance(current_char, desired)

    # for char in line:
    #   print("char: ", char)
    #   desired = calculate_desired(char)

    #   next_length = get_next_distance(char, desired)
    #   path_traveled = path_traveled + next_length
      
print(path_traveled)

      
      


        
