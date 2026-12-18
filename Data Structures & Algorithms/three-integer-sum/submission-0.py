class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_nums = sorted(nums)
        res = []
        for anchor in range(len(nums)):
            if sorted_nums[anchor] == sorted_nums[anchor - 1] and anchor > 0:
                continue
            left = anchor + 1
            right = len(nums) - 1
            while left < right:
                i = sorted_nums[anchor]
                j = sorted_nums[left]
                k = sorted_nums[right]
                if i + j + k == 0:
                    res.append([i,j,k])
                    left += 1
                    while left < right and sorted_nums[left] == sorted_nums[left-1]:
                        left += 1
                elif i + j + k < 0:
                    left += 1
                elif i + j + k > 0: 
                    right -= 1
            
        return res

                    

        