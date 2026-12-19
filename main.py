import os
from heapq import heappop, heappush


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = next(f for f in os.listdir(in_dir) if f.endswith('.in'))
    with open(os.path.join(in_dir, name), 'rb') as fh:
        data = list(map(int, fh.read().split()))
    pos = 0
    answers = []
    if data:
        t = data[0]
        pos = 1
        for _ in range(t):
            n, m, s = data[pos], data[pos + 1], data[pos + 2]
            pos += 3
            hubs = data[pos:pos + s]
            pos += s
            adj = [[] for _ in range(n)]
            for _ in range(m):
                u, v, w = data[pos], data[pos + 1], data[pos + 2]
                pos += 3
                adj[u].append((v, w))
            dist = [-1] * n
            heap = []
            push, pop = heappush, heappop
            for h in hubs:
                if dist[h] != 0:
                    dist[h] = 0
                    push(heap, (0, h))
            while heap:
                d, u = pop(heap)
                if d != dist[u]:
                    continue
                for v, w in adj[u]:
                    nd = d + w
                    if dist[v] < 0 or nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd, v))
            reached = [d for d in dist if d >= 0]
            answers.append(f'{len(reached)} {sum(reached)}')
    with open(os.path.join(out_dir, name[:-3] + '.out'), 'w') as fh:
        fh.write('\n'.join(answers) + ('\n' if answers else ''))


main()
