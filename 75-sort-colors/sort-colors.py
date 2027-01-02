class Solution(object):
   def sortColors(self, nums):
       """
       :type nums: List[int]
       :rtype: None. Do not return anything, modify nums in-place instead.
       """
       n = len(nums)
       i = -1
# Move all 0s to the beginning
       for j in range(n):
           if nums[j] == 0:
               i += 1
               nums[i], nums[j] = nums[j], nums[i]


       k = i + 1


       # Move all 1s after 0s
       for j in range(k, n):
           if nums[j] == 1:
               i += 1
               nums[i], nums[j] = nums[j], nums[i]
def main():
   nums = [2, 0, 2, 1, 1, 0]
   solution = Solution()
   solution.sortColors(nums)
   print("Sorted colors:", nums)


if __name__ == "__main__":
   main()