def sort_hyphen_words(s):
    return '-'.join(sorted(s.split('-')))

print(sort_hyphen_words("green-red-yellow-black-white"))
