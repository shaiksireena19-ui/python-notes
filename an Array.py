#interger array
import array
numbers = array.array('i',[1,2,3,4,5])
print(numbers)

#float array
import array
floats = array.array('f',[1.1,2.2,3.3])
print(floats)

#operations on array
#1.accessing elements
nums = array.array('i',[10,20,30,40])
print(nums[0])
print(nums[2])
print(nums[-1])

#2.Slicing arrays
nums = array.array('i',[10,20,30,40,50])
print(nums[1:4])
print(nums[::-1])

#3.Adding elements
nums = array.array('i',[1,2,3])
nums.append(4)
print(nums)


#insert at specific index
nums = array.array('i',[1,2,3,4,5,6])
nums.insert(1,10)
print(nums)


#4.Removing elements
nums = array.array('i',[1,2,3,4,5,6])
nums.remove(1)
print(nums)

#5.Remove elements by index
nums = array.array('i',[10,20,30,40,50])
del nums[0]
print(nums)

#Basic operations on array
nums = array.array('i',[10,20,30,40,50])
print(len(nums))
print(sum(nums))
print(max(nums))
print(min(nums))


