l = []
t = int(input("Give me the list length: "))
for x in range(t):
    c = int(input("Give me a number: "))
    l.append(c)

for i in range(len(l)):
    for b in range(len(l)):
        if b != len(l) - 1:
            if l[b] > l[b + 1]:
                l[b], l[b + 1] = l[b + 1], l[b]

print("Here is the sorted list: ", l)