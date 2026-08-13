import sys
from typing import List, Tuple


class SmoothWeightedRR:
    def __init__(self):
        self.backends = []
        self.weights = []
        self.current = []

    def set_pool(self, backends: List[Tuple[str, int]]) -> None:
        self.backends = backends
        self.weights = [backend[1] for backend in self.backends]

    def pick(self):
        if not self.current:
            self.current = self.weights.copy()
        else:
            self.current = [x + y for x, y in zip(self.current, self.weights)]

        index = self.current.index(max(self.current))
        result = self.backends[index][0]
        self.current[index] -= sum(self.weights)
        return result

    def pickn(self, n: int):
        result = []
        for _ in range(n):
            result.append(self.pick())
        return ','.join(result)


def run():
    swrr = SmoothWeightedRR()
    out = []
    for raw in sys.stdin.read().splitlines():
        line = raw.strip()
        if not line:
            continue
        parts = line.split()
        cmd = parts[0]
        if cmd == 'POOL':
            backends_and_weights = parts[1:]
            result = []
            for b_w in backends_and_weights:
                l = b_w.split(':')
                backend, weight = l[0], int(l[1])
                result.append((backend, weight))
            swrr.set_pool(result)
            out.append('OK')
        elif cmd == 'PICK':
            out.append(swrr.pick())
        elif cmd == 'PICKN':
            out.append(swrr.pickn(int(parts[1])))
    print('\n'.join(out))

if __name__ == '__main__':
    run()