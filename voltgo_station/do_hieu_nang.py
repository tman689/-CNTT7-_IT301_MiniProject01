from collections import deque
import timeit
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    # HOAN_THIEN
    ket_qua = []
    for n in cac_n:
        ds = list(range(n))
        q = LinkedQueue()
        dq = deque(range(n))
        for i in range(n):
            q.enqueue(i)

        t_list = timeit.timeit(lambda: ds.pop(0) if ds else None, number=1) if n == 0 else timeit.timeit(
            stmt="while ds: ds.pop(0)",
            globals={"ds": ds},
            number=1,
        )
        t_linked = timeit.timeit(
            stmt="while not q.is_empty(): q.dequeue()",
            globals={"q": q},
            number=1,
        )
        t_deque = timeit.timeit(
            stmt="while dq: dq.popleft()",
            globals={"dq": dq},
            number=1,
        )

        ket_qua.append((
            n,
            round(t_list * 1000, 1),
            round(t_linked * 1000, 1),
            round(t_deque * 1000, 1),
        ))
    return ket_qua