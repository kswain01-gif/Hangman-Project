"""
use this example function from class
def maxval(some_list):
  max_val= None
  for val in some_list:
    if val > max_val:
      max_val = val
  return max_val
"""

#function to loop through a list
#check if all elements in the list are less than 6
print(" ")
print("for_for_all() function")

def for_for_all(some_list):
  all_less_than_6 = True
  for val in some_list:
    if val >= 6:
      all_less_than_6 = False
  return all_less_than_6
#run tests
print ('test 1: ',for_for_all([1,5,3,4]))           #True example
print ('test 2: ',for_for_all([5,3,7,5]))           #False example
print ('test 3: ',for_for_all([9,7,2,5]))           #False example
print ('test 4: ',for_for_all([3,2,5,4]))           #True example


print(" ")
print("---")
print(" ")
print("for_for_some() function")

#returns True if at least one element in list is <6
def for_for_some(some_list):
  at_least_one= False
  for val in some_list:
    if val < 6:
      at_least_one = True
  return at_least_one

print ('test 1: ', for_for_some([7,8,7,9]))           #False example
print ('test 2: ', for_for_some([7,2,5,8]))           #True example