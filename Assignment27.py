# Input
test_str = 'CampusX best for DS students.'
repl_dict = {"best": "is the best channel", "DS": "Data-Science"}

# Replace words
words = test_str.split()
result = ' '.join([repl_dict.get(word, word) for word in words])

print(result)
