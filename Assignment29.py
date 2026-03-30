# Input
tuple_list = [("akash", 10), ("gaurav", 12), ("anand", 14), ("suraj", 20), ("akhil", 25), ("ashish", 30)]

# Convert to dictionary with list values
res = {k: [v] for k, v in tuple_list}

print(res)
