countries = ['kyrgystan', 'Switzerland', 'Italy', 'Portugal', 'Spain', 'Montenegro']
countries_2 = ['Georgia', 'New Zealand']
courses = ['Law', 'Art', 'Medicine', 'Business']
numbers = [1,3,5,2,6]

countries.append('china') #Adds a value

countries.insert(1, 'Pakistan') #Adds a value in a specific area
print (countries)

print(countries[3]) # Prints out the specific value
print (countries[-1]) #Prints out the last 

countries_2.remove('Georgia') #Removes the specific value
print(countries_2)
countries_2.append('Georgia')
print(countries_2)

countries.pop() #By default remove the last value in a list
print (countries) 
countries_2.append('Georgia')
print(countries_2)


countries.extend(countries_2) #adds 2 lists together
print(countries)

popped = courses.pop() #Shows what was removed, it removes the last value
print(popped)
print(courses)

courses.reverse() #Prints out in the reverse order
print (courses)

courses.sort() #Lists in alphabetical order
numbers.sort() #Lists in ascending order

print(courses)
print(numbers)

courses.sort(reverse=True) #prints out in descending order
numbers.sort(reverse=True) #prints out in descedning order

print(courses)
print(numbers)

sorted_courses = sorted(courses) #Prints out a sorted version without altering original
print(sorted_courses)

print(courses.index('Law')) #Finding the index for a value

print('Science' in courses) #Checks if a value exits in the list

for item in courses: #Lists each indivisual item
    print(item)

for index, item in enumerate (courses): #Prints out item with its index
    print(index, item)

for index, item in enumerate (courses, start=1): #Prints out item & index but starts with 1
    print(index, item)

course_str = ', '. join (courses ) #Prints this as Csv
print(course_str)

new_list = course_str.split(', ') #Reverts back to a list
print(new_list)

#############################################################################
##   Tuples ##
Money = ('100', '200', '300', '400')
print(Money) #Unchangeable once a tuple is made

#############################################################################
## Sets ## 

cs_courses = {'Maths', 'History', 'Geography', 'Data'}
art_courses = {'Design', 'Art', 'Math', 'History'}

print('Math' in cs_courses) # Boolean to show if a value exists 

print (cs_courses. intersection (art_courses)) # Checks for same values in both 

print (cs_courses. difference  (art_courses)) # Checks for different values in both

print (cs_courses. union (art_courses)) # prints out all values 