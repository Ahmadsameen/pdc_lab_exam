import os, time
from concurrent.futures import ProcessPoolExecutor
from sequential_process import add_watermark, sequential_process

def process_image(task):
    src, dst = task
    add_watermark(src, dst)

def parallel_process(workers, input_dir='images_dataset', output_dir_prefix='output_parallel'):
    output_dir = f"{output_dir_prefix}_{workers}"
    os.makedirs(output_dir, exist_ok=True)
    tasks = []

    for cls in sorted(os.listdir(input_dir)):
        src_path = os.path.join(input_dir, cls)
        if not os.path.isdir(src_path):
            continue
        dst_path = os.path.join(output_dir, cls)
        os.makedirs(dst_path, exist_ok=True)
        for file in os.listdir(src_path):
            if file.lower().endswith(('.jpg','.jpeg','.png')):
                src = os.path.join(src_path, file)
                dst = os.path.join(dst_path, file)
                tasks.append((src, dst))

    start = time.perf_counter()
    with ProcessPoolExecutor(max_workers=workers) as executor:
        executor.map(process_image, tasks)
    end = time.perf_counter()

    duration = end - start
    print(f"{workers} workers → {duration:.3f} s for {len(tasks)} images")
    return duration

if __name__ == "__main__":
    print("=== Parallel Processing Task ===")
    seq_time = sequential_process()
    print(f"\nSequential baseline: {seq_time:.3f}s\n")

    print("Workers | Time (s) | Speedup")
    print("------------------------------")
    for w in [2, 4, 8]:
        t = parallel_process(w)
        speedup = seq_time / t
        print(f"{w:<7}| {t:<8.3f}| {speedup:.2f}x")
