file = open("day2.txt", "r")
content = file.read()
r = 1
o = 2
y = 3
g = 4
b = 5
v = 6
total_distance = 0
ptr = r
r_set = ['o', 'y', 'g', 'b', 'v']
ptr_set = r_set

def next_line():
    global r, o, y, g, b, v
    r += 6
    o += 6
    y += 6
    g += 6
    b += 6
    v += 6


def change_set(char):
    global ptr_set
    r_set = ['o', 'y', 'g', 'b', 'v']
    o_set = ['y', 'g', 'b', 'v']
    y_set = ['g', 'b', 'v']
    g_set = ['b', 'v']
    b_set = ['v']
    v_set = []
    if char == 'r':
        ptr_set = r_set
    elif char == 'o':
        ptr_set = o_set
    elif char == 'y':
        ptr_set = y_set
    elif char == 'g':
        ptr_set = g_set
    elif char == 'b':
        ptr_set = b_set
    elif char == 'v':
        ptr_set = v_set

def calc_distance(char):
    global total_distance, ptr
    if char == 'r':
        total_distance += abs(ptr - r)
        ptr = r
    elif char == 'o':
        total_distance += abs(ptr - o)
        ptr = o
    elif char == 'y':
        total_distance += abs(ptr - y)
        ptr = y
    elif char == 'g':
        total_distance += abs(ptr - g)
        ptr = g
    elif char == 'b':
        total_distance += abs(ptr - b)
        ptr = b
    elif char == 'v':
        total_distance += abs(ptr - v)
        ptr = v


for char in content:
    if char not in ['r', 'o', 'y', 'g', 'b', 'v']:
        continue
    if char in ptr_set:
        calc_distance(char)
    elif char not in ptr_set:
        next_line()
        calc_distance(char)
    change_set(char)


print("Distance: " + str(total_distance))
