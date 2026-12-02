nums_index: list[int] = [0] * 1000
nums_occurence: list[list[int]] = [[] for _ in range(1000)]


def hashnum(num: int):
  return num 

# Find max value in file

with open("data.txt", "r", encoding="utf-8") as file:
  for line in file:
    hv = int(hashnum(line))
    current_count = nums_index[hv]
    
    if (int(line) in nums_occurence[current_count]):
      nums_occurence[current_count].remove(int(line))

    nums_index[hv] = current_count+1
    nums_occurence[current_count+1].append(int(line))
    
# Find the 3 top indicies with the largest numbers
def find_largest_non_empty_index(arr):
    # Starts from the last index and moves backward; stops at the first non-empty list
    return next((i for i in range(len(arr) - 1, -1, -1) if arr[i]), -1)

most_occurences = find_largest_non_empty_index(nums_occurence)
print(most_occurences)


print(nums_occurence[:3])

most_freq_nums: list[int] = []
loop = True
index = 0
while loop:
  current = nums_occurence[most_occurences - index]
  index = index + 1

  if (len(most_freq_nums) >= 3): 
    loop = False
    continue

  most_freq_nums.extend(current)

print(most_freq_nums)

    


   