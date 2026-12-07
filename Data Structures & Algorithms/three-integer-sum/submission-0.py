class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        res=[]
        nums.sort()

        for i in range(len(nums)-2):
            start=i+1
            end=len(nums)-1
            if i>0 and nums[i]==nums[i-1]:
                continue

            while start < end :
                delta = nums[i] + nums[start]  + nums[end] 
                if delta == 0:
                    if start>i+1 and nums[start] == nums[start - 1]:
                        start+=1
                    elif end!=len(nums)-1 and nums[end] == nums[end + 1]:
                        end-=1
                    else:
                        res.append([nums[i], nums[start],nums[end]])
                        start+=1
                    
                if delta>0:
                    end-=1
                if delta<0:
                    start+=1
        return res
            

        
        pass