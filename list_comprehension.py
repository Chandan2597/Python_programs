#LIST COMPREHENSION
#create a list of list using list comprehension
list_of_lists = []
for num1 in range(4):
    #append an empty sublist inside the list
    list_of_lists.append([])

    for num2 in range(3):
        #append the elements within the sublist
        list_of_lists[num1].append(num2)
print(list_of_lists)



#using list comprehension we can write the same thing as
list_of_list=[[num2 for num2 in range(3)] for num1 in range(4) if num1>=1]
print(list_of_list)



#Create a tuple of weekdays and remove the word 'day' from each tuple element
days=('Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday')

days_without_day= tuple([day[:-3] for day in days])
print(days_without_day)


#SET COMPREHENSION
first_letters=set()
for day in days:
    first_letters.add(day[0])
print(first_letters)

#using set comprehension
first_letter={day[0] for day in days}
print(first_letter)


#DICTIONARY COMPREHENSION
country_city_list=[('India','New Delhi'),('Australia','Canberra'),('United States','Washington DC'),('England','London')]
country_city_dict=dict(country_city_list)
print(country_city_dict)

#Swap the keys and values for this dictionary
swapped={}
for country,city in country_city_dict.items():
    swapped[city]=country
#print(swapped)

#using dictionary comprehension
flipped={city: country for country,city in country_city_dict.items()}
#print(flipped)

#we can further add conditionals
flipped={city: country for country,city in country_city_dict.items() if country[0] in ['E','A']}
#print(flipped)

#new dictionary comprehension
flipped1={country[:2]:city[-2:] for country, city in country_city_dict.items()}
print(flipped1)