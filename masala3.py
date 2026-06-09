s = input('matn kiriting: ')
c = input('belgini kiriting: ')
l = list(s)
new = [i*2 if i == c else i for i in l]
# for i in l:
#     if i == c:
#         i=i*2
#     new.append(i)

s = ''.join(new)
print(s)
