# s=set()
# duplicate_count=0
# for i in range(1,10):
#      num=int(input(f"enter number{i+1}:"))
#      if num in s:
#          duplicate_count=duplicate_count+1
#      else:
#          s.add(num)
# print(s)
# print(duplicate_count)

#elememts preset in 1 set but not other set
# A={1,2,3,4,5}
# B={1,23,3,6,8,4,9}
# C=set()
# for i in A:
#     if i not in B:
#      C.add(i)
# for i in B:
#     if i not in A:
#         C.add(i)
# print(C)        
 
#password validator 
password=input("enter password")
chars=(password)
uppercase="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lowercase="abcdefghijklmnopqrstuvwxyz"
digits="1234567890"
has_upper=False
has_lower=False
has_digits=False
for ch in chars:
    if ch in uppercase:
     has_upper=True
    if ch in lowercase:
     has_lower=True
    if ch in digits:
     has_digits=True
if has_upper and has_lower and has_digits:
    print("valid password")
else:
    print("invalid password")   
if not has_upper:
    print("enter atleast one uppercase letter")
if not has_lower:
    print("enter atleast one loweercase letter")
if not has_digits:
    print("enter atleast one digits")
    