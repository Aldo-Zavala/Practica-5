class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rx = self.find(x)
        ry = self.find(y)

        if rx != ry:
            if self.rank[rx] < self.rank[ry]:
                self.parent[rx] = ry
            elif self.rank[rx] > self.rank[ry]:
                self.parent[ry] = rx
            else:
                self.parent[ry] = rx
                self.rank[rx] += 1
            return True
        return False


def kruskal(edges, num_nodes, modo="minimo"):
    print("\n========================================")
    print(f" ÁRBOL DE {'MÍNIMO' if modo=='minimo' else 'MÁXIMO'} COSTO - KRUSKAL")
    print("========================================\n")

    # Ordenar aristas
    edges_sorted = sorted(edges, key=lambda x: x[2], reverse=(modo == "maximo"))

    print("Aristas ordenadas:")
    for u, v, w in edges_sorted:
        print(f"  {u} -- {v}  (peso: {w})")

    uf = UnionFind(num_nodes)
    mst = []
    total_cost = 0

    print("\nProceso paso a paso:\n")

    for u, v, w in edges_sorted:
        print(f"Evaluando arista {u} -- {v} (peso {w})...")

        if uf.union(u, v):
            mst.append((u, v, w))
            total_cost += w
            print("  ✔ Se agrega al árbol (no forma ciclo).")
        else:
            print("  ✘ Se descarta (formaría ciclo).")

        print()

    print("========================================")
    print(" Árbol resultante:")
    for u, v, w in mst:
        print(f"  {u} -- {v}  (peso: {w})")

    print(f"\nCosto total del árbol: {total_cost}")
    print("========================================\n")

    return mst, total_cost


# ---------------------------------------------------------
# EJEMPLO PARA PROBAR
# ---------------------------------------------------------
if __name__ == "__main__":
    # (u, v, peso)
    edges = [
        (0, 1, 4),
        (0, 2, 3),
        (1, 2, 1),
        (1, 3, 2),
        (2, 3, 4),
        (3, 4, 2),
        (4, 5, 6)
    ]

    num_nodes = 6

    # Árbol de Mínimo Costo
    kruskal(edges, num_nodes, modo="minimo")

    # Árbol de Máximo Costo
    kruskal(edges, num_nodes, modo="maximo")