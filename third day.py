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
# print(largest) # find largest word in sentence

# s = "programming"
# visited = ""

# for i in range(len(s)):
#     count = 0

#     if s[i] not in visited:
#         for j in range(len(s)):
#             if s[i] == s[j]:
#                 count = count + 1

#         if count > 1:
#             print(s[i])
#             visited = visited + s[i]

