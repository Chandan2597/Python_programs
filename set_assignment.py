sn1 = {21,34,56, 'name'}
sn2 = {'shop','job','name','item'}
sn1.difference_update(sn2)
sn1-=sn2
print(sorted(sn1))
print(sorted(sn2))