import argparse
from collections import deque


def load_device_map(path):
    with open(path) as f:
        lines = f.read().splitlines()
    device_map = {}
    for line in lines:
        s, ts = line.split(": ")
        device_map[s] = ts.split(" ")
    return device_map


def build_graph(device_map):
    nodes = set(device_map.keys())
    for targets in device_map.values():
        nodes.update(targets)
    id_to_name = sorted(nodes)
    node_to_id = {name: i for i, name in enumerate(id_to_name)}
    adjacency = [[] for _ in id_to_name]
    for src, targets in device_map.items():
        src_id = node_to_id[src]
        adjacency[src_id] = [node_to_id[t] for t in targets]
    return node_to_id, id_to_name, adjacency


def topo_sort(adjacency):
    n = len(adjacency)
    indegree = [0] * n
    for src in range(n):
        for dst in adjacency[src]:
            indegree[dst] += 1
    queue = deque(i for i, d in enumerate(indegree) if d == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for dst in adjacency[node]:
            indegree[dst] -= 1
            if indegree[dst] == 0:
                queue.append(dst)
    if len(order) != n:
        raise ValueError("Cycle detected: graph is not a DAG")
    return order


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="day11/input.txt")
    args = parser.parse_args()

    device_map = load_device_map(args.input)
    node_to_id, id_to_name, adjacency = build_graph(device_map)

    start_id = node_to_id["svr"]
    out_id = node_to_id.get("out")
    if out_id is None:
        raise ValueError("Missing 'out' node in input")

    adjacency[out_id] = []
    order = topo_sort(adjacency)

    n = len(adjacency)
    dp = [[0, 0, 0, 0] for _ in range(n)]

    for node in reversed(order):
        if node == out_id:
            continue
        mask_current = 0
        if id_to_name[node] == "dac":
            mask_current |= 1
        if id_to_name[node] == "fft":
            mask_current |= 2
        for target in adjacency[node]:
            if target == out_id:
                dp[node][mask_current] += 1
                continue
            for child_mask in range(4):
                dp[node][mask_current | child_mask] += dp[target][child_mask]

    total_paths = sum(dp[start_id])
    target_paths = dp[start_id][3]

    print(f"Number of completed paths: {total_paths}")
    print(
        "Number of completed paths containing both 'dac' and 'fft': "
        f"{target_paths}"
    )


if __name__ == "__main__":
    main()
