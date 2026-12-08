from collections import deque
from typing import Any

def stack_push(st: list, item: Any) -> None:
    st.append(item)

def stack_pop(st: list) -> Any:
    if stack_is_empty(st):
        raise IndexError("Stack is empty") from None
    return st.pop()

def stack_peek(st: list) -> Any | None:
    return st[-1] if st else None

def stack_is_empty(st: list) -> bool:
    return not bool(st)

def queue_enqueue(q: deque, item: Any) -> None:
    q.append(item)

def queue_dequeue(q: deque) -> Any:
    if queue_is_empty(q):
        raise IndexError("Queue is empty") from None
    return q.popleft()

def queue_peek(q: deque) -> Any | None:
    return q[0] if q else None

def queue_is_empty(q: deque) -> bool:
    return not bool(q)

def is_balanced(s: str) -> bool:
    st: list[str] = []
    pairs = {")": "(", "]": "[", "}": "{"}

    for ch in s:
        if ch in "([{":
            stack_push(st, ch)
        elif ch in pairs:
            if stack_is_empty(st) or stack_pop(st) != pairs[ch]:
                return False

    return stack_is_empty(st)