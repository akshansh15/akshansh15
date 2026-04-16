import sys

def second_min_max(nums):
    if len(nums) < 2: return [-1,-1]
    
    for num in nums:
        max = -sys.maxint - 1
        secondMax = -sys.maxint - 1
        min = sys.maxint
        secondMin = sys.maxint
        
        if num > max:
            secondMax = max
            max = num
        elif max > num and secondMax < num:
            secondMax = num
        
        if num < min:
            secondMin = min
            min = num
        
        elif num < secondMin  and num > min:
            secondMin = num
            
    return [secondMin, secondMax]
            
nums = [10,20,30,40,50]
print(second_min_max(nums))