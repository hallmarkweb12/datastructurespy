tuple = ()
print(tuple)
tuple = (1,2,4)
print(tuple)
tuple = (2,"WELCOME",2.4)
print(tuple)
tuple = ("coding",[2,3,4],(1,3,4))
print(tuple)
tuple = ('f','o','o','t','c','a','l','r')
print(tuple[0])
print(tuple[4])
new = ("days",[4,6,7],(1,5,9))
print(new[0][3])
print(new[1][2])
print("Sliced:",tuple[1:3])
for letter in (tuple):
    print("Hello",letter)


set = {1,2,2,3,3,4,4,4,5,5,6,7}
print("Set:",set)
set.add(8)
print("Updated Set:",set)
set1 = set
set2 = {2,3,5,6}
print("Set 1:",set1)
print("Set 2:",set2)
print("Difference:")
print(set1.difference(set2))
print("Symettric Difference:")
print(set1.symmetric_difference(set2))

sets1 = {"Black","Blue"}
sets2  = {"Orange","Yellow","Blue"}
print("Original Sets")
print(sets1)
print(sets2)
sett = sets1.union(sets2)
print("Union of the two sets")
print(sett)

setx = {"Red","Green"}
sety = {"Green","Grey"}
print("Original Sets")
print(setx)
print(sety)
print("Intersection of both sets")
setz = (setx.intersection(sety))
print(setz)