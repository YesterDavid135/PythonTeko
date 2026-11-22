print("A")
# Programm A
a = [1, 2, 3]
b = a
c = a[:]
b.append(4)
print(a, c)
print(a is b, a == c, a is c)

print("B")
# Programm B
m = [[0, 0], [0, 0]]
k = m.copy()
k[0][0] = 5
k[1] = [7, 7]
print(m)
print(k)

print("C")
# Programm C
def leeren(liste):
    liste.clear()
x = [1, 2]
leeren(x)
print(x)

print("D")
# Programm D
t = (1, [2, 3])
t[1].append(4)
print(t)
d = {t[0]: "eins"}
print(d)
