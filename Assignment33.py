def count_case(s):
    upper = sum(1 for ch in s if ch.isupper())
    lower = sum(1 for ch in s if ch.islower())
    print("No. of Upper case characters:", upper)
    print("No. of Lower case Characters:", lower)

count_case('CampusX is an Online Mentorship Program fOr EnginEering studentS.')
