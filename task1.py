#функція реверсування однозв'язного списку

def reverse(self):
    prev = None
    cur = self.head
    while cur:
        next_node = cur.next
        cur.next = prev
        prev = cur
        cur = next_node
    self.head = prev

#сортування вставками і злиття

def sort(self):
    sorted_head = None
    cur = self.head

    while cur:
        next_node = cur.next
        if sorted_head is None or cur.data < sorted_head.data:
            cur.next = sorted_head
            sorted_head = cur
        else:
            temp = sorted_head
            while temp.next and temp.next.data < cur.data:
                temp = temp.next
            cur.next = temp.next
            temp.next = cur
        cur = next_node

    self.head = sorted_head

def merge_sorted_lists(list1, list2):
    merged = LinkedList()
    a = list1.head
    b = list2.head

    if a is None:
        merged.head = b
        return merged
    if b is None:
        merged.head = a
        return merged

    if a.data <= b.data:
        merged.head = a
        a = a.next
    else:
        merged.head = b
        b = b.next

    cur = merged.head

    while a and b:
        if a.data <= b.data:
            cur.next = a
            a = a.next
        else:
            cur.next = b
            b = b.next
        cur = cur.next

    cur.next = a if a else b
    return merged
