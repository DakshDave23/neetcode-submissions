class Solution:

    def merge(self, st, end, mid, nums, n):
        arr = []
        i = st
        j = mid +1
        while(i <= mid and j<=end):
            if(nums[i] <= nums[j]):
                arr.append(nums[i])
                i+=1
            else:
                arr.append(nums[j])
                j+=1
        while(i<=mid):
            arr.append(nums[i])
            i+=1
        while(j<=end):
            arr.append(nums[j])
            j+=1
        for l in range(st,end+1):
            nums[l] = arr[l-st]

    def mergeSort(self, st, end, nums, n):
        if(st >= end):
            return
        mid = st + (end-st)//2
        self.mergeSort(st, mid, nums, n)
        self.mergeSort(mid+1, end, nums, n)
        self.merge(st,end,mid,nums, n)


    def sortArray(self, nums: List[int]) -> List[int]:
        n = len(nums)
        st = 0
        end = n-1
        self.mergeSort(st,end,nums,n)
        return nums


        