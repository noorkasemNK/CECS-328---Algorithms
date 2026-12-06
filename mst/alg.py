
import re

class UnionFind:
    def __init__(self, size):
        self.parent = list(range(size))
        self.rank = [0] * size

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        px = self.find(x)
        py = self.find(y)
        if px == py:
            return False
        if self.rank[px] < self.rank[py]:
            self.parent[px] = py
        elif self.rank[px] > self.rank[py]:
            self.parent[py] = px
        else:
            self.parent[py] = px
            self.rank[px] += 1
        return True


def read_graph(filename):
    try:
        with open(filename, 'r') as f:
            content = f.read().strip()


        matches = re.findall(r'\{(\d+),\s*(\d+),\s*([+-]?\d*\.?\d+(?:[eE][-+]?\d+)?)\}', content)

        edges = []
        nodes = set()

        for u_str, v_str, w_str in matches:
            try:
                u = int(u_str)
                v = int(v_str)
                w = float(w_str)
                edges.append((w, u, v))
                nodes.add(u)
                nodes.add(v)
            except ValueError:
                continue

        if not edges:
            print(f"Warning: No valid edges found in {filename}")
            return [], 0


        if nodes:
            max_node = max(nodes)
            n = max_node + 1
        else:
            n = 0

        return edges, n

    except FileNotFoundError:
        print(f"Error: {filename} not found")
        return [], 0
    except Exception as e:
        print(f"Error reading {filename}: {e}")
        return [], 0


def kruskal_mst(filename):
    edges, n = read_graph(filename)
    if n <= 1 or not edges:
        return None

    edges.sort()

    uf = UnionFind(n)
    total_weight = 0.0
    used_edges = 0

    for w, u, v in edges:
        if uf.union(u, v):
            total_weight += w
            used_edges += 1
            if used_edges == n - 1:
                break


    if used_edges < n - 1:
        print(f"  Note: Graph may be disconnected ({used_edges} edges used, needed {n-1})")

    return total_weight


def main():
    print("MST weights for files 1.txt to 10.txt\n")
    for i in range(1, 11):
        filename = f"{i}.txt"
        weight = kruskal_mst(filename)
        if weight is not None:
            print(f"{filename:8}  MST weight = {weight:.5f}")
        else:
            print(f"{filename:8}  Could not compute MST")


if __name__ == "__main__":
    main()