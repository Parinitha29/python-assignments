def closest_point(points, query):
    dist = lambda p: (p[0] - query[0])**2 + (p[1] - query[1])**2
    nearest = min(points, key=dist)
    print(f"Nearest to {query} is {nearest}")

closest_point([(1,1),(2,2),(3,3),(4,4)], (0,0))