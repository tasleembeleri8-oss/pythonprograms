original_list = [1, 2, 2, 3, 1, 4, 2, 4]
unique_list = []

for item in original_list:
    if item not in unique_list:
        unique_list.append(item)

print(f"Unique List: {unique_list}")