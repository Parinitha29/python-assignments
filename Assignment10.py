import re

lst = ['campusxIs', 'bestFor', 'dataScientist']

result = [re.sub(r'([a-z])([A-Z])', r'\1 \2', s) for s in lst]

print(result)
