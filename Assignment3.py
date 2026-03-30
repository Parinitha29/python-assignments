candy_list = ['Jelly Belly', 'kit Kat','Double Bubble',' Milky way', 'Three Musketeers']
no_of_items = [10, 20, 34, 74, 32]

# Loop through both lists using zip
for candy, count in zip(candy_list, no_of_items):
    
    print(f"{candy}-{count}")