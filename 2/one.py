# roygbv

colors = ("r", "o", "y", "g", "b", "v")
total_colors = len(colors)
path_traveled = 0
cycle_pos = 0
last_char = "r"

def get_length(current_index, next_index):
  path_traveled = 0
  if (next_index <= current_index):
    path_traveled = path_traveled + len(colors) - current_index + next_index
  else:
    path_traveled = path_traveled + next_index - current_index

  return path_traveled

 

with open("data.txt", "r", encoding="utf-8") as file:
  # Expect only one line.
  for line in file:
    # Go through each char in the path input

    for char in line:
      current_index = colors.index(last_char)
      next_index = colors.index(char)

      path_traveled = get_length(current_index, next_index) + path_traveled
      
      last_char = char


print(path_traveled)


 
      
