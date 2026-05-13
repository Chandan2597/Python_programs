# Create your dictionary below with keys as position of the alphabet and the value of the key will be the alphabet itself

# Create a list of numbers from 0 to 26 using the range() function
list_of_numbers = list(range(27))

# Create the list of alphabets. Hint use the split() method
alphabets = " ,a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w,x,y,z"
alphabet_list = alphabets.split(',')

print(alphabet_list)

# Create a dictionary by zipping together the above two lists
alphabet_dict = dict(zip(list_of_numbers,alphabet_list))


# Print your dictionary to double check;
print(alphabet_dict)