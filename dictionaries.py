student = {'name': 'John', 'age' : 25, 'courses' :['Math', 'English']}
print (student)

print(student ['name']) # Prints out the value stored in name 
print(student ['courses']) # Prints out the value stored in courses

student['phone'] = '5555-5555' #Adds a value into the dictionaries
print(student.get('phone', 'Not Found')) #Checks if a value exists

student['name'] = 'Jane' #Changes the value in a key
print (student)

student.update ({'name': 'ronaldo', 'age': 33, 'plate' : 222})#changes multiple values at once
print(student)

del student ['age'] #Removes a key
print(student)

print(len(student)) #prints out the lenght of the dictionaries
print(student.keys()) #prints out the keys
print(student.values()) #prints out all the values
print(student.items()) #prints out all items 

for key in student:
    print(key) 

for key, value in student.items():
    print(key, value)

