#1.WAPTP ANY MESSAGE 10 TIMES

# i = 1
# while i <= 10:
#     print("I am unstoppable !!! ")
#     i+=1

# 2. WAPTP n natural numbers

# n = int(input("enter the number :"))
# i=1
# while i<=n:
#     print(i)
#     i+=1

# 3. WAPTP even numbers between the range 1 to 100.abs

# i = 2
# while i<=100:
#     print(i)
#     i+=2

# i=1
# while i<=100:
#     if i % 2 == 0 :
#         print(i)
#     i+=2

# 3. WAPTP the multiplication table of n

# p = int(input('Enter the number : '))
# i=1
# while i<11:
#     print(f'{p} x {i} = {p*i}')
#     i+=1

#4. WAPTP the sum of individual gigits of a given number.(without converting into string)

# k = int(input('Enter the number : '))
# sum = 0
# while k>0:
#     d=k%10
#     sum +=d
#     k=k//10
# print(sum)


#4. WAPTP the sum of individual gigits of a given number.(without converting into string)

# k = int(input('Enter the number : '))
# sum =1
# while k>0:
#     d=k%10
#     sum *=d
#     k=k//10
# print(sum)


#5. wapt reverse the given integer (without converting to string)

# n = int(input('Enter the number : '))
# reverse = 0
# while n>0:
#     k= n%10
#     reverse = reverse *10+k
#     n= n//10
#     print(reverse)



#6. WAPT find the required output
# s1 ='100111001'
# s2 ='001101010'
# out = 4

# s1 ='100111001'
# s2 ='001101010'
# index =0
# out=0
# while index<len(s1):
#     if s1[index]==s2[index]:
#         out+=1
#     index+=1
# print(out)



# 2. WAPT reverse a string without using slicing.abs
# string = input("Enter string: ")
# rev = ''

# for char in string:
#     rev = char + rev
# print(f"Reverse of {string} is: {rev}")


#3. WAPT replace space by '*'
# Input => 'life is good', Output => 'lile*is*good'abs
# inp = 'life is good'
# out = ''

#  for char in inp:
#      if char !=' ':
#         out = out + char
#      else:
#         out = out + '*'
#      print(out)

#4. WAPT get required output
#  s = 'Happy Birthday'abs
#  out = {'Happy':5, 'Birthday':8}

# s = 'Happy Birthday'
# word = ''
# out = {}

# for char in s:
#     if char !=' ':
#         word += char
#     else:
#         out[word]=len(word)
#         word = ''
# out[word]=len(word)
# print(out)

# s = 'Happy Birthday'
# out = {}
# for word in s.split():
#     out [word] = len(word)
# print(out)



# range()

# Q. WAPTP all numbers from 1 to 10.
# for num in range(1,11)
    #print(num)


    #Q. WAPTP the all character and it's index value of a string.  
        # s = input("Enter string: ")
        # for index in range()
        #     print(f"{index} - {s[index]}")


