#1.
import array
nums = array.array('i',[1,2,3,4,5])
print(nums[0])
print(nums[-1])

#2.
nums =array.array('i',[2,3,4,5])
print(nums[2:5])

#3.
nums = array.array('i',[1,2,3,4,5,6,7,8])
print(nums[-5:-2])

#4.
nums = array.array('i',[1,2,3,4,5,6])
print(nums[::2])

#5.
nums = array.array('i',[5,10,15,20,25,30])
slice_arr = nums[:4]
total = 0
for num in slice_arr:
    total += num
print("sliced array:",slice_arr)
print("sum:",total)

#6.
print(nums[::-1])

