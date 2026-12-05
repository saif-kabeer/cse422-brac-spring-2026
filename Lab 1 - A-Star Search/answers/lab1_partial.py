with open('Lab-1 sample input.txt', 'r') as file:
    node = file.readline()
    path = file.readline()
    file.readline()
print(node)

htable = {
    "INTRO": 4,
    "MATH": 3,
    "PROG": 4,
    "DS": 2,
    "FT": 0
}
print(htable)

fgraph = {
    "INTRO - MATH": 2,
    "INTRO - PROG": 4,
    "MATH - DS": 3,
    "PROG - DS": 2,
    "DS - AI": 2,
    "AI - FT": 1
}

print(fgraph)
