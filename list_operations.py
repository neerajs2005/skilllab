# List operations

#Concatenation: One list may be concatenated with itself or another list
#using ‘+’ operator.

List1 = [1, 2, 3, 4] 
List2 = [5, 6, 7, 8]
concat_List = List1 + List2
print(concat_List)


#Repeating the elements of the list: We can use the ‘*’ operator to repeat
#the list elements as many times as we want.
print('Repeating the elements of the list')
my_List = [1, 2, 3, 4] 
print(my_List*2)


#Membership Check of an element in a list: We can check whether a specific
#element is a part/ member of a list or not.
print("Membership Check of an element in a list")
my_List = [1, 2, 3, 4, 5, 6]
print(my_List)
print(3 in my_List)
print(10 in my_List)
print(10 not in my_List)



#Iterating through the list: We can iterate through each item within the list
#by employing a for a loop.
print('Iterating through the list')
my_List = [1, 2, 3, 4, 5] 
for n in my_List:
      print(n)


#Finding the length of List in python: len() method is used to get the
#length of the list.

my_List = [1, 2, 3, 4, 5]
print("length of list is ",len(my_List))

#In Python, we can access the elements stored in a range of indexes
#using the slicing operator (:). The index put on the left side of the slicing
#operator is inclusive, and that mentioned on the right side is excluded.

#Slice itself means part of something. So when we want to access elements stored at some part or range in a list we use slicing.

my_List = ['i', 'n', 't', 'v', 'i', 'e', 'w', 'b', 'i', 't']
# Accessing elements from index beginning to 5th index
print(my_List[:6])
# Accessing elements from index 3 to 6
print(my_List[3:7])
# Accessing elements from index 5 to end
print(my_List[5:])
# Accessing elements from beginning to end
print(my_List[:])
# Accessing elements from beginning to 4th index
print(my_List[:-6])

#slicing can be used to change, remove/delete multiple elements from the list.
List = [1, 2, 3, 4, 5, 6, 7, 8]
print(List)
# Changing elements from index 2nd to 5th
List[2:5] = [1, 1, 1]
print(List)
# Deletion multiple items from the List
del List[2:6]
print(List)

#List comprehension: Using List comprehension is one of the best possible ways
#to iterate over a list. List comprehension makes the program look more elegant and
#easily understandable.

my_List = ['p', 'y', 't', 'h', 'o', 'n']
# iterating using List Comprehension
[print(x, end = ' ') for x in my_List]

#enumerate() in python allows us to loop through elements as well as the index
#within the list. This is helpful when we want to traverse only certain index
#elements in the list based on certain condition(s).

my_List = ['p', 'y', 't', 'h', 'o', 'n']
# iterating using enumerate
for i, item in enumerate(my_List):
    if i%2 == 0:
            print()
            print(i, item)

my_List = ['p','p', 'y', 'y', 't', 'h', 'o', 'n']
print('The element p is found at',my_List.index('p'))
print('The element y is found at',my_List.index('y'))



