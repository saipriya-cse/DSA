# prices=[7,1,5,3,6,4]
# min_price=prices[0]
# profit=0
# for i in range(1,len(prices)):
#     if prices[i]<min_price:
#         min_price=prices[i]
#     current_profit=prices[i]-min_price
#     if current_profit>profit:
#         profit=current_profit
# print(profit) ###find out the profit


# arr=[3,5,10,6,9]
# largest=arr[0]
# for i in (arr):
#     if i>largest:
#         largest=i
# print(largest)

# arr=[3,5,10,6,9]
# smallest=arr[0]
# for i in (arr):
#     if i<smallest:
#         smallest=i
# print(smallest)


# s="hello"
# result=""
# for i in s:
#     if i=="e":
#         result=result+"o"
#     elif i=="o":
#         result=result+"e"
#     else:
#         result=result+i
# print(result)

# s="python is programing language"   
# word=""
# largest=""
# for i in s:
#     if i!=" ":
#         word=word+i
#     else:
#         if len(word)>len(largest):
#             largest=word
#         word=""
# if len(word)>len(largest):
#     largest=word
#     word=""
# print(largest)


# arr=[10,20,30,40,50]
# largest=arr[0]
# second=arr[0]
# for i in arr:
#     if i>largest:
#         second=largest
#         largest=i
#     elif i>second and i!=largest:
#         second=i
# print(second)

# n=5
# for i in range(n):
#     print("*"*i)

# n=5
# for i in range(n,0,-1):
#     print("*"*i)

# n=5
# for i in range(n):
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print()


# n=5
# number=0
# for i in range(n):
#     for j in range(i):
#         number=number+1
#         print(number,end=" ")
#     print()


# n=5
# for i in range(n):
#     for j in range(n):
#         if i==0 or i==n-1 or j==0 or j==n-1:
#             print("*",end=" ")
#         else:
#          print(" ",end=" ")
#     print()
n=5
# for i in range(n):
#     for j in range(2*n-1):
#         if j==n-1-i or j==n-1+i or i==n-1:
#             print("*",end=" ")
#         else:
#          print(" ",end=" ")
#     print()