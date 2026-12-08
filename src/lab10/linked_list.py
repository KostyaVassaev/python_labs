from typing import Any, Iterable

class Node:
    def __init__(self, value: Any, next: "Node | None" = None) -> None:
        self.value = value
        self.next = next

def ll_from_list(values: Iterable[Any]) -> Node | None:
    head: Node | None = None
    tail: Node | None = None

    for val in values:
        node = Node(val)
        if head is None:
            head = node
            tail = node
        else:
            assert tail is not None
            tail.next = node
            tail = node

    return head

def ll_to_list(head: Node | None) -> list[Any]:
    result: list[Any] = []
    cur = head
    while cur is not None:
        result.append(cur.value)
        cur = cur.next
    return result

def ll_length(head: Node | None) -> int:
    cnt = 0
    cur = head
    while cur is not None:
        cnt += 1
        cur = cur.next
    return cnt

def ll_prepend(head: Node | None, value: Any) -> Node:
    return Node(value, next=head)

def ll_append(head: Node | None, value: Any) -> Node:
    new_node = Node(value)
    if head is None:
        return new_node

    cur = head
    while cur.next is not None:
        cur = cur.next
    cur.next = new_node
    return head

def ll_insert(head: Node | None, idx: int, value: Any) -> Node:
    if idx < 0:
        raise IndexError("Index out of range")
    if idx == 0:
        return ll_prepend(head, value)

    cur = head
    pos = 0
    while cur is not None and pos < idx - 1:
        cur = cur.next
        pos += 1

    if cur is None:
        raise IndexError("Index out of range")

    cur.next = Node(value, next=cur.next)
    return head

def ll_remove(head: Node | None, value: Any) -> Node | None:
    if head is None:
        raise ValueError(f"{value!r} not in linked list")

    if head.value == value:
        return head.next

    prev = head
    cur = head.next
    while cur is not None:
        if cur.value == value:
            prev.next = cur.next
            return head
        prev = cur
        cur = cur.next

    raise ValueError(f"{value!r} not in linked list")

def ll_reverse(head: Node | None) -> Node | None:
    prev: Node | None = None
    cur = head

    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt

    return prev

def ll_repr(head: Node | None) -> str:
    if head is None:
        return "None"

    parts: list[str] = []
    cur: Node | None = head
    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    parts.append("None")

    return " -> ".join(parts)