import sys

class RoundRobin:
    def __init__(self):
        self.pool = []
        self.idx = 0

    def set_pool(self, names):
        self.pool = list(names)
        self.idx = 0

    def pick(self):
        # TODO: return the next backend in round-robin order
        # advance the internal counter so the next call returns the next
        pass

    def reset(self):
        # TODO: reset counter to 0 without changing pool
        pass


def main():
    rr = RoundRobin()
    out = []
    for raw in sys.stdin.read().splitlines():
        line = raw.strip()
        if not line:
            continue
        parts = line.split()
        cmd = parts[0]
        if cmd == 'POOL':
            rr.set_pool(parts[1:])
            out.append('OK')
        elif cmd == 'PICK':
            out.append(rr.pick())
        elif cmd == 'RESET':
            rr.reset()
            out.append('OK')
    print('\n'.join(out))


if __name__ == '__main__':
    main()
