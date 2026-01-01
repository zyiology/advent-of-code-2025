def main():
    with open("day11/input.txt") as f:
        lines = f.read().splitlines()
        device_map = {}
        for line in lines:
            s, ts = line.split(": ")
            device_map[s] = []
            for t in ts.split(" "):
                device_map[s].append(t)

    print(device_map)
    paths = [["you"]]
    completed_paths = set()
    while True:
        new_paths = []
        for path in paths:
            current = path[-1]
            for target in device_map[current]:
                if target not in path:
                    if target == "out":
                        completed_paths.add(tuple(path + [target]))
                        continue
                    new_path = path.copy()
                    new_path.append(target)
                    new_paths.append(new_path)
                else:
                    raise ValueError("Cycle detected")
        paths = new_paths
        if not paths:
            break
    print(f"Number of completed paths: {len(completed_paths)}")



        

if __name__ == "__main__":
    main()