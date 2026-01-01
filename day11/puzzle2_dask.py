import argparse
from dask import delayed, compute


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


def build_seeds(start_id, cut_depth, adjacency, id_to_name, out_id):
    start_name = id_to_name[start_id]
    stack = [(start_id, 1 << start_id, start_name == "dac", start_name == "fft", 0)]
    seeds = []
    count = 0
    target_count = 0

    while stack:
        node_id, visited_mask, has_dac, has_fft, depth = stack.pop()
        if depth == cut_depth:
            seeds.append((node_id, visited_mask, has_dac, has_fft))
            continue
        for target_id in adjacency[node_id]:
            if target_id == out_id:
                count += 1
                if has_dac and has_fft:
                    target_count += 1
                continue
            bit = 1 << target_id
            if visited_mask & bit:
                raise ValueError("Cycle detected")
            name = id_to_name[target_id]
            stack.append(
                (
                    target_id,
                    visited_mask | bit,
                    has_dac or (name == "dac"),
                    has_fft or (name == "fft"),
                    depth + 1,
                )
            )
    return seeds, count, target_count


def dfs_count(start_state, adjacency, id_to_name, out_id):
    stack = [start_state]
    count = 0
    target_count = 0

    while stack:
        node_id, visited_mask, has_dac, has_fft = stack.pop()
        for target_id in adjacency[node_id]:
            if target_id == out_id:
                count += 1
                if has_dac and has_fft:
                    target_count += 1
                continue
            bit = 1 << target_id
            if visited_mask & bit:
                raise ValueError("Cycle detected")
            name = id_to_name[target_id]
            stack.append(
                (
                    target_id,
                    visited_mask | bit,
                    has_dac or (name == "dac"),
                    has_fft or (name == "fft"),
                )
            )
    return count, target_count


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="day11/input.txt")
    parser.add_argument("--cut-depth", type=int, default=6)
    parser.add_argument("--scheduler", default="processes")
    args = parser.parse_args()

    device_map = load_device_map(args.input)
    node_to_id, id_to_name, adjacency = build_graph(device_map)

    start_id = node_to_id["svr"]
    out_id = node_to_id.get("out")
    if out_id is None:
        raise ValueError("Missing 'out' node in input")

    seeds, seed_count, seed_target_count = build_seeds(
        start_id, args.cut_depth, adjacency, id_to_name, out_id
    )

    tasks = [
        delayed(dfs_count)(seed, adjacency, id_to_name, out_id) for seed in seeds
    ]
    if tasks:
        results = compute(*tasks, scheduler=args.scheduler)
    else:
        results = []

    total = seed_count
    total_target = seed_target_count
    for count, target_count in results:
        total += count
        total_target += target_count

    print(f"Seeded subtrees: {len(seeds)}")
    print(f"Number of completed paths: {total}")
    print(
        "Number of completed paths containing both 'dac' and 'fft': "
        f"{total_target}"
    )


if __name__ == "__main__":
    main()
