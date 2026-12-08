# Структуры данных без классов: стек, очередь, односвязный список и бенчмарки

Для реализации использовались стандартные средства Python: встроенный `list` для представления стека, `collections.deque` для реализации двусторонней очереди, модуль `timeit` для замера производительности, а также вспомогательные функции вывода таблиц и записи CSV из предыдущих лабораторных работ.

```py
from collections import deque
import timeit
from pathlib import Path
```

---

## Теоретическая часть

| Структура данных | Принцип работы | Базовые операции и асимптотика | Типичные применения |
| :--- | :--- | :--- | :--- |
| **Стек (Stack)** | **LIFO** (*Last In, First Out* - последним пришёл, первым ушёл) | `push` - `O(1)` амортизированно<br>`pop` - `O(1)`<br>`peek` - `O(1)` | История действий (undo/redo), обход в глубину (DFS), проверка скобочных последовательностей |
| **Очередь (Queue)** | **FIFO** (*First In, First Out* - первым пришёл, первым ушёл) | `enqueue` - `O(1)`<br>`dequeue` - `O(1)`<br>`peek` - `O(1)` | Очереди задач (job queue), обход в ширину (BFS), сетевые и файловые буферы |
| **Односвязный список (Singly Linked List)** | Цепочка узлов `Node(value, next)`, расположенных в памяти не подряд | `prepend` - `O(1)`<br>`append` (без `tail`) - `O(n)`<br>Доступ по индексу / поиск - `O(n)` | Базовый строительный блок для стеков, очередей и хеш-таблиц с цепочками |

---

## Задание A - модуль `src/lab10/structures.py`

### Стек (`list`)

Стек представлен обычным списком `list`, где вершиной является последний элемент (`st[-1]`).

| Функция | Назначение | Сложность |
| :--- | :--- | :--- |
| `stack_push(st, item)` | Добавляет элемент на вершину стека через `st.append(item)` | `O(1)` |
| `stack_pop(st)` | Снимает и возвращает верхний элемент; при пустом стеке выбрасывает `IndexError("Stack is empty")` | `O(1)` |
| `stack_peek(st)` | Возвращает верхний элемент без удаления или `None`, если стек пуст | `O(1)` |
| `stack_is_empty(st)` | Возвращает `True`, если стек пуст, иначе `False` | `O(1)` |

**Пример использования:**

```py
from src.lab10.structures import stack_push, stack_pop, stack_peek, stack_is_empty

st = []
stack_push(st, 10)
stack_push(st, 20)
print(stack_peek(st))      # 20
print(stack_pop(st))       # 20
print(stack_is_empty(st))  # False
```

### Очередь (`collections.deque`)

Очередь представлена двусторонней очередью `deque`, где голова находится слева, а хвост - справа.

| Функция | Назначение | Сложность |
| :--- | :--- | :--- |
| `queue_enqueue(q, item)` | Добавляет элемент в конец очереди через `q.append(item)` | `O(1)` |
| `queue_dequeue(q)` | Извлекает и возвращает первый элемент через `q.popleft()`; при пустой очереди выбрасывает `IndexError("Queue is empty")` | `O(1)` |
| `queue_peek(q)` | Возвращает первый элемент без удаления или `None`, если очередь пуста | `O(1)` |
| `queue_is_empty(q)` | Возвращает `True`, если очередь пуста, иначе `False` | `O(1)` |

**Пример использования:**

```py
from collections import deque
from src.lab10.structures import queue_enqueue, queue_dequeue, queue_peek, queue_is_empty

q = deque()
queue_enqueue(q, "first")
queue_enqueue(q, "second")
print(queue_peek(q))      # 'first'
print(queue_dequeue(q))   # 'first'
print(queue_is_empty(q))  # False
```

### Проверка скобочной последовательности (`is_balanced`)

**Код:**

```py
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
```

Функция проверяет корректность расстановки скобок `()`, `[]`, `{}` за один проход `O(n)` с использованием стека, игнорируя все остальные символы.

**Пример использования:**

```py
from src.lab10.structures import is_balanced

print(is_balanced("([]{})"))       # True
print(is_balanced("a + (b * [c])")) # True
print(is_balanced("([)]"))         # False
print(is_balanced("(("))           # False
print(is_balanced(""))             # True
```

---

## Задание B - модуль `src/lab10/linked_list.py`

### Узел `Node` и представление списка

Единственный класс в работе - `Node`, содержащий только конструктор `__init__` с полями `value` и `next`. Сам список задаётся ссылкой на первый узел (`head: Node | None`). Поскольку вставка в начало или удаление первого узла меняют голову списка, все модифицирующие функции возвращают актуальный `head`.

```py
class Node:
    def __init__(self, value: Any, next: "Node | None" = None) -> None:
        self.value = value
        self.next = next
```

### Реализованные функции

| Функция | Назначение и поведение | Сложность |
| :--- | :--- | :--- |
| `ll_from_list(values)` | Собирает односвязный список из итерируемого объекта; для пустого списка возвращает `None` | `O(n)` |
| `ll_to_list(head)` | Преобразует связный список обратно в обычный `list` от головы к хвосту | `O(n)` |
| `ll_length(head)` | Подсчитывает количество узлов проходом от `head` | `O(n)` |
| `ll_prepend(head, value)` | Создаёт новый узел перед `head` и возвращает новую голову списка | `O(1)` |
| `ll_append(head, value)` | Добавляет новый узел в конец списка и возвращает голову | `O(n)` |
| `ll_insert(head, idx, value)` | Вставляет элемент по индексу `idx` в диапазоне `[0, len]`; при выходе за границы выбрасывает `IndexError` | `O(n)` |
| `ll_remove(head, value)` | Удаляет первое вхождение узла со значением `value`; если значение не найдено, выбрасывает `ValueError` | `O(n)` |
| `ll_reverse(head)` | Разворачивает список на месте итеративно с помощью трёх указателей (`prev`, `cur`, `nxt`) без выделения новой памяти | `O(n)` |
| `ll_repr(head)` | Формирует строковое представление вида `[1] -> [2] -> [3] -> None` (для пустого списка - `None`) | `O(n)` |

**Пример использования:**

```py
from src.lab10.linked_list import (
    ll_from_list, ll_prepend, ll_append, ll_insert, ll_remove, ll_reverse, ll_repr
)

head = ll_from_list([1, 2, 3])
print(ll_repr(head))          # [1] -> [2] -> [3] -> None

head = ll_prepend(head, 0)
head = ll_append(head, 4)
head = ll_insert(head, 2, 99)
head = ll_remove(head, 99)
print(ll_repr(head))          # [0] -> [1] -> [2] -> [3] -> [4] -> None

head = ll_reverse(head)
print(ll_repr(head))          # [4] -> [3] -> [2] -> [1] -> [0] -> None
```

---

## Задание C - бенчмарки (`src/lab10/bench.py`)

Скрипт через `timeit` измеряет время выполнения `n` операций (`n = 10_000` и `n = 100_000`) для двух сценариев:
1. Извлечение из начала очереди: `list.pop(0)` против `deque.popleft()`.
2. Вставка в начало коллекции: `list.insert(0, x)` против `head = ll_prepend(head, x)`.

Результаты выводятся в консоль с помощью `table_print` и сохраняются в файл [bench.csv](../../data/lab10/bench.csv) через `write_csv`.

### Выводы по результатам бенчмарков

**Почему `list.pop(0)` и `list.insert(0, x)` работают медленно:**

Внутренне `list` в Python реализован как непрерывный массив указателей в памяти. При удалении первого элемента (`pop(0)`) или вставке в нулевую позицию (`insert(0, x)`) интерпретатору приходится сдвигать в памяти все оставшиеся `n - 1` элементов на одну позицию влево или вправо. Из-за этого одна операция занимает `O(n)`, а серия из `n` таких операций выполняется за квадратичное время `O(n²)`. При увеличении `n` в 10 раз (со `10 000` до `100 000`) время работы `list` возрастает примерно в **100 раз**.

**Почему `deque.popleft()` и `ll_prepend()` не замедляются с ростом `n`:**

`collections.deque` реализован как двусвязный список блоков фиксированного размера, поэтому снятие элемента с левого края (`popleft()`) сводится к сдвигу указателя и выполняется за константное время `O(1)`. Аналогично `ll_prepend(head, x)` лишь создаёт новый объект `Node` и записывает в его поле `next` текущую ссылку `head` - никакие существующие узлы в памяти не перемещаются, поэтому операция всегда занимает `O(1)`, а суммарное время `n` вставок растёт строго линейно `O(n)` (при росте `n` в 10 раз время увеличивается примерно в 10 раз).

---

## Демонстрация работы

### Тест 1: работа стека, очереди и `is_balanced` (`structures.py`)

![A1_structures_demo](../../images/lab10/A1_structures_demo.png)

### Тест 2: операции над односвязным списком и `ll_reverse` (`linked_list.py`)

![B1_linked_list_demo](../../images/lab10/B1_linked_list_demo.png)

### Тест 3: запуск бенчмарков (`bench.py`)

Команда запуска:
```bash
py -m src.lab10.bench
```

![C1_bench_table](../../images/lab10/C1_bench_table.png)

Итоговый файл с результатами замеров: [bench.csv](../../data/lab10/bench.csv)

---

## Обработка ошибок

### Кейс 1: извлечение из пустого стека и пустой очереди (`IndexError`)

![ERR_empty_stack](../../images/lab10/ERR_empty_stack.png)

![ERR_empty_queue](../../images/lab10/ERR_empty_queue.png)

### Кейс 2: выход индекса за границы при вставке в список (`IndexError`) и удаление несуществующего значения (`ValueError`)

![ERR_linked_list_1](../../images/lab10/ERR_linked_list_1.png)

![ERR_linked_list_2](../../images/lab10/ERR_linked_list_2.png)