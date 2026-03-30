# Input
Str1 = "hands-on data science mentorship progrAm with live classes at affordable fee only on CampusX"

# Define all vowels (case-sensitive)
vowels = set('aeiouAEIOU')

# Extract unique vowels from string
found_vowels = set([ch for ch in Str1 if ch in vowels])

# Output
print("No of unique vowels -", len(found_vowels))
