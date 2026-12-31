# arr=[2,3,5,9,17]
# target=12
# for i in range(len(arr)):
#     for j in range(i+1,len(arr)):
#         if arr[i]+arr[j]==target:
#          print(i,j)  # two sum of arrays

# arr=[2,5,7,8,12,9]
# target=15
# for i in range(len(arr)):
#     for j in range(i+1,len(arr)):
#         for k in range(j+1,len(arr)):
#             if arr[i]+arr[j]+arr[k]==target:
#                 print(i,j,k) # sum of three arrays






# arr = [1, 2, 3, 5]

# total = 0
# sum = 0

# for i in range(1, 6):
#     total = total + i

# for i in range(len(arr)):
#     sum = sum + arr[i]

# missing = total - sum

# print("Missing value:", missing) # multiple missing values

# arr = [1, 2, 3, 5]

# sum = 0
# total = 0

# for i in range(1, len(arr) + 2):
#     total = total + i

# for i in range(len(arr)):
#     sum = sum + arr[i]

# missing = total - sum

# print("Missing value:", missing)



# s="python is programming language"
# word=""
# largest=""
# for i in s:
#     if i!="":
#         word=word+i
#     else:
#         if len(word)>len(largest):
#             largest=word
#             word=""
# if len(word)>len(largest):
#     largest=word
#     word=""
# print(largest)

# arr=[5,54,34,53,11]
# largest=arr[0]
# for i in arr:
#     if i>largest:
#         largest=i
# print(largest)

# arr=[23,14,54,33,65,99]
# largest=arr[0]
# second=arr[0]
# for i in arr:
#     if i>largest:
#         second=largest
#         largest=i
#     elif i>second and i!=largest:
#         second=i
# print(second)