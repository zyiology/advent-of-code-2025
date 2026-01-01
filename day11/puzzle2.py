def main():
    with open("day11/input.txt") as f:
        lines = f.read().splitlines()
        device_map = {}
        for line in lines:
            s, ts = line.split(": ")
            device_map[s] = []
            for t in ts.split(" "):
                device_map[s].append(t)

    print(len(device_map))
    paths_stack = [["svr"]]
    # completed_paths = set()
    count = 0
    target_count = 0

    while paths_stack:
        path = paths_stack.pop()
        current = path[-1]
        for target in device_map[current]:
            if target not in path:
                if target == "out":
                    count += 1
                    if count % 500000 == 0:
                        print(f"Completed paths so far: {count}")
                    if "dac" in path and "fft" in path:
                        target_count += 1
                    continue

                new_path = path.copy()
                new_path.append(target)
                paths_stack.append(new_path)
            else:
                raise ValueError("Cycle detected")

    print(f"Number of completed paths: {count}")
    print(f"Number of completed paths containing both 'dac' and 'fft': {target_count}")



        

if __name__ == "__main__":
    main()