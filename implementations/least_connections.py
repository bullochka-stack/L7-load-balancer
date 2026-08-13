import sys
from typing import List


class LeastConnections:
    def __init__(self):
        self.backends = {}

    def set_pool(self, backends: List[str]) -> None:
        self.backends = {backend: 0 for backend in backends}

    def pick(self) -> str:
        min_backend_count = float('inf')
        min_backend_name = None
        for backend, count in self.backends.items():
            if count < min_backend_count:
                min_backend_count = count
                min_backend_name = backend

        self.backends[min_backend_name] += 1
        return min_backend_name

    def done(self, backend: str) -> None:
        count = self.backends[backend]
        if count == 0:
            return
        self.backends[backend] -= 1

    def status(self) -> str:
        result = ''
        for backend, count in self.backends.items():
            result += f'{backend}:{count}\n'
        return result


def run():
    lc = LeastConnections()
    out = []
    for raw in sys.stdin.read().splitlines():
        line = raw.strip()
        if not line:
            continue
        parts = line.split()
        cmd = parts[0]
        if cmd == 'POOL':
            lc.set_pool(parts[1:])
            out.append('OK')
        elif cmd == 'PICK':
            out.append(lc.pick())
        elif cmd == 'DONE':
            lc.done(parts[1])
            out.append('OK')
        elif cmd == 'STATUS':
            out.append(lc.status())
    print('\n'.join(out))


if __name__ == '__main__':
    run()
