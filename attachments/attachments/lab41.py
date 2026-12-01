lst=list(map(int,input("Enter list elements:").split()))
new_lst=[]
for x in lst:
  if x not in new_lst:
     new_lst.append(x)
print("List after removing duplicates:",new_lst)
