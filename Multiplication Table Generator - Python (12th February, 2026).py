#This is a multiplication table generator📝📜👨🏼‍💻

print('Multiplication Table Generator 📝📜👨🏼‍💻🧾📖🖊')
print('---------------------------------------------')

number = int(input('Enter a number: '))

print('Multiplication Table of:', number)
print('--------------------------------')

for i in range(1,11):
    print(f'{number} x {i} = {number * i}')
print('-----------------------')