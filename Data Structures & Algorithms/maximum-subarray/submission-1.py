class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        #At nums[i] you are storing the best possible subarray sum that includes
        #nums[i] 

        #You do this bc at every point, you are deciding whether to continue
        #the current subarray or start a new one. The new choice is self explanatory
        #However, continuing means adding onto the best subarray that nums[i-1] is in
        
        #you return max nums because at the end, every nums[i] will be the best 
        #sum with nums[i] ending it and the subarray has to end at some i.


        for i in range(1, len(nums)):
            nums[i] = max(nums[i-1] + nums[i], nums[i])
        
        return max(nums)