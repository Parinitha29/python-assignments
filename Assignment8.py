lst = ['CampusX is a channel', 'for data-science', 'aspirants.']

result = []
for s in lst:
    result.extend(s.split())

print(result)
