mi_tuple = (1,2, (20,30),3)
print(type(mi_tuple))
print(mi_tuple[2][1])

mi_tuple = list(mi_tuple)
print(type(mi_tuple))

t = (1,2,3)
x,y,z = t
print(x,y,z)

t2 = (1,2,3,1)
print(t2.count(1))
print(t2.index(2))