# Problem 3: Count Pairs Less Than Target
# Input:
# # nums = [1, 3, 2, 5, 4]
# target = 6
# Task:
# Count how many unique pairs have a sum less than the target.
# Hint: Use two pointers after sorting. Don’t forget to move pointers correctly!

class Solution(object):
    def answer(self,nums,target):
        i=0
        j=len(nums)-1
        nums=[(nums,i)for i, nums in enumerate(nums)]
        nums.sort(key=lambda x:x[0])
        result=[]
        while(i<j):
            sum=nums[i][0]+nums[j][0]
            if sum>target:
                result.append(nums[i][0],nums[j][0])
      