
#sds = " Hello "

#print (len(sds))
#print (sds[2])
#print (sds[0])
#print (sds[-1])
#print (sds[-3])

sound = 'ha'
audio = 'bla bla'

time = sound + audio

#sound = sound * 5
print (time )

name = "John"
age = 36
name_age = f'my name is {name} and i am {age} years old'
#name_age += str(age)

print (name_age)

num = 10
num2 = 20

num_sum = f' the sum of {num} and {num2} is {num + num2}'

print (num_sum)

str_uppercase = "hello world"
uppercase = str_uppercase.upper()
print (uppercase)

goal = ' apple banana '
goal_stripped = goal.replace(' melon ', ' mango')
print (goal_stripped)

kaju = ' pista '
pista = kaju.split()
print (pista)

lala = ['kaka ', 'lala']
join_lala = ''.join(lala)

print (join_lala)

kor = ' jannat '
kor_mama = kor.startswith( ' jannat ')
kor_mama2 = kor.endswith( ' jannat ')
hisaab = ' world  '
hisaab_index = hisaab.find(' world ')

print (kor_mama, kor_mama2, hisaab_index)

first_name = 'John'
last_name = 'Doe'

full_name = first_name + ' '  + last_name
print(full_name)
address = '123 Main Street'  
address += ' Apartment 4B' 

print(address) 