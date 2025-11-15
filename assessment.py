#1.	Write a program using a while loop to print numbers from 1 to 10.
"""
i = 1

while i <= 10:
    print(i)
    i +=1
    
"""


#2.	Write a program to print all even numbers between 1 and 50 using a for loop.

# i = 1
"""
while i <= 50:
    print(i)
    i +=2"""
    
    
    
"""while i <= 50: 
    if i%2==0:
        print(i)
        
    i +=1
"""
    
   
"""for i in range(1, 51):
    if i % 2 == 0:
        print(i)
    
"""

"""for i in range(2, 51, 2):
    print(i)
"""

#3.	Write a program to calculate the sum of numbers from 1 to 100 using a while loop.

"""sum = 0
i = 1

while i <= 100:
    sum +=i # sum = sum + i
    i+=1
    
print(sum)"""


# 4.	Using a for loop, print each character of a string given by the user.

# user_input = input("enter a string: ")

# for i in user_input:
#     print(i)

# i = 0
"""
while i < len(user_input):
    print(user_input[i])
    i+=1
"""

# 5.	Write a program that prints the multiplication table of a number using a for loop.


# Task

#6.	Write a program to reverse a number using a while loop.

"""temp = int(input("Enter a number: "))
reverser_number = 0


while temp != 0:
    rem = temp % 10 # 123 > 3 > 2 > 1
    reverser_number = (reverser_number  * 10) + rem
    temp = temp // 10 # 12 # 1 
    
print(reverser_number) """
"""
count = 0
user_number = int(input("Enter a number: "))

temp = user_number

while temp !=0:
    temp = temp // 10
    count +=1
print(count)

"""

#9.	Write a program to find the factorial of a number using a for loop.

num = int(input("Enter a number: "))

fact = 1

for i in range(num, 0, -1):
    fact = fact * i


