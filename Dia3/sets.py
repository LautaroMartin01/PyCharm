mi_set = ({1,2,3,4,5})
print(type(mi_set))
print(mi_set)

otro_set = {1,2,3}
print(type(otro_set))
print(otro_set)

s1 = {1,2,3}
s2 = {3,4,5}
s3 = s1.union(s2)

print(s3)

s1.remove(1)
print(s1)

s1.add(1)
print(s1)

s1.discard(7)
print(s1)

sorteo = s1.pop()
print(sorteo)

s1.clear()
print(s1)