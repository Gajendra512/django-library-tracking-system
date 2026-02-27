import random
'''
Create a list of 10 random numbers between 1 and 20.
Filter Numbers Below 10 (List Comprehension)
Filter Numbers Below 10 (Using filter)
'''


rand_list = [ int(random.random() * 20) for i in range(10)]
print(rand_list)

list_comprehension_below_10 = [i for i in rand_list if i<10]
print(list_comprehension_below_10)

list_comprehension_below_10 = list(filter(lambda x:x<10, rand_list))
print(list_comprehension_below_10)