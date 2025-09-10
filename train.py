# # # Problem 1: Two Sum

# # # Input:

# # # nums = [3, 1, 5, 7]
# # # target = 8


# # # Task:
# # # Find indices of two numbers that sum to target. Use enumerate + sort + two pointers.

# # # Hint: Start by enumerating and sorting.
# # class Solution(object):
# #     def answer(self,nums,target):
       
# #         i=0
# #         j=len(nums)-1
# #         nums=[(nums,i)for i,nums in enumerate(nums)]
# #         print(nums)
# #         nums.sort(key=lambda x:x[0])
# #         print(nums)
     
# #         while(i<j):
# #             sum=nums[i][0]+nums[j][0]
# #             if sum == target:
# #                 return nums[i][1],nums[j][1]
# #             elif sum< target:
# #                 i+=1
# #             else:
# #                 j-=1 
# # nums=[3,1,5,7]
# # target=12                  
# # sol = Solution()
# # print("Answer:", sol.answer(nums, target))                   

# #############################Number 2########################
# Problem 2: Closest Pair to Target

# Input:

# nums = [1, 2, 4, 5,]
# target = 8


# Task:
# Find indices of two numbers whose sum is closest to the target.

# Hint: Use the two-pointer approach but instead of returning immediately on sum==target, keep track of the closest sum so far.

class Solution(object):
    def answer(self,nums,target):
       
        i=0
        j=len(nums)-1
        closest_sum=float('inf')
        result=[]
        nums=[(nums,i) for i,nums in enumerate(nums)]
        nums.sort(key=lambda x:x[0])
        while(i<j):
            total=nums[i][0]+nums[j][0]
            if abs(target-total) < abs(target-closest_sum):
                closest_sum=total
                result = [nums[i][1], nums[j][1]]
            if total<target:
                i+=1
            else:
                j-=1  
        return result              
nums=[10,2,3,4,15]
target=26
sol=Solution()
print(f"Answer is",sol.answer(nums,target))                