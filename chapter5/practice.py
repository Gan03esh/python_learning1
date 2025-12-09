# =============problem1==============================
# words={
# #     "madat":"help",
# #     "pani":"water",
# #     "bhook":"hunger",
# #     "safai":"cleaning",
# #     "dost":"friend"
# # }
# # user=input("Enter a word in Hindi: ")
# # print(words[user])

# =============problem2==============================
# s=set()
# user=input("Enter the no1: ")
# s.add(int(user))
# user=input("Enter the no2: ")
# s.add(int(user))
# user=input("Enter the no3: ")
# s.add(int(user))
# user=input("Enter the no4: ")
# s.add(int(user))
# user=input("Enter the no5: ")
# s.add(int(user))
# user=input("Enter the no6: ")
# s.add(int(user))
# user=input("Enter the no7: ")
# s.add(int(user))
# user=input("Enter the no8: ")
# s.add(int(user))
# print(s)
# =============problem3==============================
# s=set()
# s.add(int(20))
# s.add('20')
# print(s)
# =============problem4==============================
# s=set()
# s.add(int(20))
# s.add('20')
# s.add(20.0)
# print(s.__len__())

# =============problem5==============================
# s={}
# print(type(s))

# =============problem6==============================
d={}
name=input("Enter the name: ")
lang=input("Enter the language: ")
d.update({name:lang})
name=input("Enter the name: ")
lang=input("Enter the language: ")
d.update({name:lang})
name=input("Enter the name: ")
lang=input("Enter the language: ")
d.update({name:lang})
name=input("Enter the name: ")
lang=input("Enter the language: ")
d.update({name:lang})
print(d)