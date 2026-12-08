import csv
import timeit
from collections import deque
import sys
from pathlib import Path

current_dir = Path(__file__).resolve().parent
project_root = current_dir.parent.parent
src_path = project_root / "src"
sys.path.append(str(src_path))

from lab10.linked_list import Node, ll_prepend
from lab04.io_txt_csv import write_csv
from lib.outputting import table_print

def bench_queue(n: int) -> tuple[float, float]:
    lst = list(range(n))
    dq = deque(range(n))

    t_list = timeit.timeit(lambda: lst.pop(0), number=n)
    t_deque = timeit.timeit(lambda: dq.popleft(), number=n)
    return t_list, t_deque

def bench_prepend(n: int) -> tuple[float, float]:
    lst: list[int] = []
    t_list = timeit.timeit(lambda: lst.insert(0, 1), number=n)

    def run_ll() -> None:
        head: Node | None = None
        for i in range(n):
            head = ll_prepend(head, i)

    t_ll = timeit.timeit(run_ll, number=1)
    return t_list, t_ll

def save_csv(path: Path, header: list[str], rows: list[list[str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)

def main() -> None:
    sizes = [10_000, 100_000]
    header = ["операция", "n", "list (с)", "deque/ll (с)", "во сколько раз"]
    rows: list[list[str]] = []

    for n in sizes:
        t_list_q, t_deque_q = bench_queue(n)
        ratio_q = t_list_q / t_deque_q if t_deque_q > 0 else 0.0
        rows.append([
            "queue pop(0) vs popleft()",
            str(n),
            f"{t_list_q:.6f}",
            f"{t_deque_q:.6f}",
            f"{ratio_q:.1f}x",
        ])

    for n in sizes:
        t_list_p, t_ll_p = bench_prepend(n)
        ratio_p = t_list_p / t_ll_p if t_ll_p > 0 else 0.0
        rows.append([
            "prepend insert(0) vs ll_prepend",
            str(n),
            f"{t_list_p:.6f}",
            f"{t_ll_p:.6f}",
            f"{ratio_p:.1f}x",
        ])

    table_print(rows, header=tuple(header))

    out_path = project_root / "data" / "lab10" / "bench.csv"
    write_csv(rows, out_path, header=header)

if __name__ == "__main__":
    main()