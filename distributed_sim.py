import os, time
from multiprocessing import Process, Manager
from sequential_process import add_watermark, sequential_process

def worker(node_name, subset, output_dir, return_dict):
    start = time.perf_counter()
    for src, dst in subset:
        add_watermark(src, dst)
    end = time.perf_counter()
    duration = end - start
    return_dict[node_name] = duration
    print(f"{node_name} processed {len(subset)} images in {duration:.3f}s")

def simulate_distributed(input_dir='images_dataset', output_dir='output_dist'):
    seq_time = sequential_process(input_dir=input_dir, output_dir='tmp_seq_baseline')
    print(f"\nSequential baseline: {seq_time:.3f}s\n")

    all_tasks = []
    for cls in os.listdir(input_dir):
        src_path = os.path.join(input_dir, cls)
        if not os.path.isdir(src_path):
            continue
        dst_path = os.path.join(output_dir, cls)
        os.makedirs(dst_path, exist_ok=True)
        for file in os.listdir(src_path):
            if file.lower().endswith(('.jpg', '.jpeg', '.png')):
                all_tasks.append((os.path.join(src_path, file), os.path.join(dst_path, file)))

    half = len(all_tasks) // 2
    node1_tasks = all_tasks[:half]
    node2_tasks = all_tasks[half:]

    manager = Manager()
    return_dict = manager.dict()
    os.makedirs(output_dir, exist_ok=True)

    p1 = Process(target=worker, args=("Node 1", node1_tasks, output_dir, return_dict))
    p2 = Process(target=worker, args=("Node 2", node2_tasks, output_dir, return_dict))

    start = time.perf_counter()
    p1.start(); p2.start()
    p1.join(); p2.join()
    end = time.perf_counter()

    total_time = end - start
    n1_time = return_dict.get("Node 1", 0)
    n2_time = return_dict.get("Node 2", 0)

    print("\nSummary")
    print(f"Node 1 time: {n1_time:.3f}")
    print(f"Node 2 time: {n2_time:.3f}")
    print(f"Total time: {total_time:.3f}")
    print(f"Efficienc: {seq_time / total_time:.2f}x over sequential")

if __name__ == "__main__":
    simulate_distributed()
