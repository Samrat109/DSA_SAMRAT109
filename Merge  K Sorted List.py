#You are given an array of k linked-lists lists, each linked-list is sorted in ascending order.

#Merge all the linked-lists into one sorted linked-list and return it.

import heapq

class Solution(object):
    def mergeKLists(self, lists):

        dummy = ListNode(0)
        current = dummy

        heap = []

        # Add the first node of every linked list
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, i, node))

        # Process the smallest node
        while heap:

            value, i, node = heapq.heappop(heap)

            current.next = node
            current = current.next

            # Add the next node from the same list
            if node.next:
                heapq.heappush(
                    heap,
                    (node.next.val, i, node.next)
                )

        current.next = None

        return dummy.next