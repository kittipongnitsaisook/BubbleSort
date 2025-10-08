class BubbleSorter :
    def __init__(self,nums):
        self.list = nums
        pass

    def display(self):
        print(self.list)
    
    def sort(self):
        print()
        for i in range(len(self.list)-1):
            for j in range(len(self.list) - 1, i, -1):
                if self.list[j] < self.list[j-1]:
                    self.list[j],self.list[j-1] = self.list[j-1],self.list[j]
            print("round",i+1,self.list)
        print()

if __name__ == "__main__":
    nums = [64, 34, 25, 12, 22, 11,90]
    sorter = BubbleSorter(nums)

    print("Before sorting:")
    sorter.display()

    sorter.sort()

    print("After sorting:")
    sorter.display()