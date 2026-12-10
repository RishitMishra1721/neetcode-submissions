class Solution:
    def search(self, nums: List[int], target: int) -> int:
        a=len(nums)-1
        b=0
        c=0
        while(b<=a):
            c=(a+b)//2
            if (nums[c]==target) :
                return c
            elif (nums[c]<target) :
                b=c+1
         
            elif (nums[c]>target) :
                a=c-1
    
        return -1  

 
        