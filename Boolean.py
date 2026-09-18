language = 'Java'
if language == 'python':
    print('Language is python')
elif language == 'Java':
    print('Language is Java')
else: 
    print('no match')

user = 'Admin'
logged_in = False
if user == 'Admin' and logged_in:
    print ('YoooHoooo')
else:
    print('Nah blud clart')

user = 'Admin'
logged_in = False
if user == 'Admin' or logged_in:
    print ('yo boyy')
else:
    print('Nah blud clart')


a = [1,2,3,4]
b = [1,2,3,4]
print (id(a))
print (id(b))

print(a == b) 
print(a is b )

# False Values:
    # False
    # None
    # Zero of any numeric type
    # Any empty sequence. For example, '', (), [].
    # Any empty mapping. For example, {}.

condition = False

if condition:
    print('Evaluated to True')
else:
    print('Evaluated to False')