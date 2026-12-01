lst=list(map(int,input("Enter list elements:").split()))
unique=list(set(lst))
unique.sort()
if len(unique)>=2:
   print("Second largest element:",unique[-2])
else:
    print("second largest element does not exist")
   
