def concatList(l1,l2):
    head = Node()
    tail = head

    while l1 and l2:
        if l1.val < l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next

        tail = tail.next    
    tail.next = l1 or l2
    return head.next

def findHalf(head):
    slow = head
    fast = head.next

    while fast and fast.next:
        slow = slow.next 
        fast = fast.next.next
    
    return slow


def mergeSort(head):
    if not head or not head.next:
        return head

    firstHalf = findHalf(head)
    secondHalf = firstHalf.next
    firstHalf.next = None
    left = mergeSort(head)
    right = mergeSort(secondHalf)

    return concatList(left,right)




class Node:
    def __init__(self,val=0,next=None):
        self.val = val
        self.next = next
    

val4 = Node(3)
val3 = Node(1, val4)
val2 = Node(5, val3)
val1 = Node(7, val2)

res = mergeSort(val1)
while res:
    print(res.val)
    res = res.next 
