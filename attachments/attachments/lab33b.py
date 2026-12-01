def vote(age):
 check=lambda age:"You are eligible to vote" if age>=18 else "You are not eligible to vote"
 return check(age)
age=int(input("Enter your age:"))
print(vote(age))
