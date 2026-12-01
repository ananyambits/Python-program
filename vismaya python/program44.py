# Program to find the second largest element in a list

my_list = [10, 20, 5, 8, 30, 25]

unique_list = list(set(my_list))
unique_list.sort()

print("Second largest element:", unique_list[-2])

