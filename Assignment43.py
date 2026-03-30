s = "Hands-On Data Science"
vowels = 'aeiou'

res = list(filter(lambda ch: ch.lower() in vowels, s))
print(res)
