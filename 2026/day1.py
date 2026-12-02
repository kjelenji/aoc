from collections import OrderedDict


file = open("day1.txt", "r")
content = file.read()
dict = {}
for line in content.split('\n'):
    if line in dict:
        dict[line] += 1
    else:
        dict[line] = 1
most_common = sorted(dict, key=dict.get, reverse=True)[:3]
least_common = sorted(dict, key=dict.get)[:3]
res_most = 1
res_least = 1
num = 1
for i in most_common:
    num = int(i)
    res_most *= num
for i in least_common:
    num = int(i)
    res_least *= num
print("Most Common: " + str(res_most))
print("Least Common: " + str(res_least))

file.close()
