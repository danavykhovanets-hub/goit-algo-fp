import uuid
import heapq
from collections import deque

import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, val, color="#87CEEB"):  # skyblue
        self.left = None
        self.right = None
        self.val = val
        self.color = color
        self.id = str(uuid.uuid4())


def heap_to_tree(arr):
    """Масив купи -> дерево"""
    if not arr:
        return None
    nodes = [Node(v) for v in arr]
    for i in range(len(nodes)):
        li = 2 * i + 1
        ri = 2 * i + 2
        if li < len(nodes):
            nodes[i].left = nodes[li]
        if ri < len(nodes):
            nodes[i].right = nodes[ri]
    return nodes[0]


def build_graph(root, g, pos, x=0, y=0, layer=1):
    """Додає вузли/ребра в networkx"""
    if root is None:
        return
    g.add_node(root.id, label=str(root.val), color=root.color)

    if root.left:
        g.add_edge(root.id, root.left.id)
        lx = x - 1 / 2**layer
        pos[root.left.id] = (lx, y - 1)
        build_graph(root.left, g, pos, lx, y - 1, layer + 1)

    if root.right:
        g.add_edge(root.id, root.right.id)
        rx = x + 1 / 2**layer
        pos[root.right.id] = (rx, y - 1)
        build_graph(root.right, g, pos, rx, y - 1, layer + 1)


def draw(root, title=""):
    g = nx.DiGraph()
    pos = {root.id: (0, 0)}
    build_graph(root, g, pos)

    colors = [data["color"] for _, data in g.nodes(data=True)]
    labels = {n: data["label"] for n, data in g.nodes(data=True)}

    plt.clf()
    plt.title(title)
    nx.draw(g, pos=pos, labels=labels, arrows=False, node_size=2200, node_color=colors)
    plt.pause(0.6)


def reset_colors(root):
    """Скидає кольори всіх вузлів (ітеративно)."""
    q = deque([root])
    while q:
        n = q.popleft()
        n.color = "#87CEEB"
        if n.left:
            q.append(n.left)
        if n.right:
            q.append(n.right)


def make_colors(n):
    """n кольорів від темного до світлого (hex)."""
    start = 30   # темно
    end = 220    # світло
    if n <= 1:
        return ["#1E1E1E"]
    colors = []
    for i in range(n):
        v = start + (end - start) * i // (n - 1)
        colors.append(f"#{v:02X}{v:02X}{v:02X}")  # відтінки сірого (RGB)
    return colors


def bfs_nodes(root):
    order = []
    q = deque([root])
    while q:
        n = q.popleft()
        order.append(n)
        if n.left:
            q.append(n.left)
        if n.right:
            q.append(n.right)
    return order


def dfs_nodes(root):
    order = []
    stack = [root]
    while stack:
        n = stack.pop()
        order.append(n)
        if n.right:
            stack.append(n.right)
        if n.left:
            stack.append(n.left)
    return order


def visualize(root, mode):
    reset_colors(root)

    if mode == "bfs":
        order = bfs_nodes(root)
        name = "BFS (ширина)"
    else:
        order = dfs_nodes(root)
        name = "DFS (глибина)"

    colors = make_colors(len(order))

    plt.figure(figsize=(10, 6))
    for i, node in enumerate(order):
        node.color = colors[i]
        draw(root, f"{name}: крок {i+1}, відвідали {node.val}")

    plt.show()


def main():
    nums = [4, 10, 3, 5, 1, 8, 2]
    heapq.heapify(nums)            # робимо купу (мін-heap)
    root = heap_to_tree(nums)      # купа -> дерево

    mode = input("Обхід (bfs/dfs): ").strip().lower()
    if mode not in ("bfs", "dfs"):
        print("Введи 'bfs' або 'dfs'")
        return

    visualize(root, mode)


if __name__ == "__main__":
    main()

