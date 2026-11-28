# 5. Write a Python program to remove duplicates from a list.

number=[9,8,9,7,3,9,6]
rem=[]
for i in number:
    if i not in rem:
        rem.append(i)
print(rem)