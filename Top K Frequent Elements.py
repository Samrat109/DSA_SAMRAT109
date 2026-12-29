#347. Top K Frequent Elements
#Given an integer array nums and an integer k, return the k most frequent elements. You may return the answer in any order.

class Solution(object):
    def topKFrequent(self, nums, k):

        # Step 1: Count frequency
        freq = Counter(nums)

        # Step 2: Create a heap
        heap = []

        # Step 3: Insert frequency and element
        for num, count in freq.items():
            heapq.heappush(heap, (-count, num))

        # Step 4: Extract k most frequent elements
        result = []

        for i in range(k):
            count, num = heapq.heappop(heap)
            result.append(num)

        return result