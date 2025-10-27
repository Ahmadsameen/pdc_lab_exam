import os, time
from PIL import Image, ImageDraw

def add_watermark(img_path, output_path, text="Watermark"):
    img = Image.open(img_path).convert("RGB")
    img = img.resize((128,128))
    draw = ImageDraw.Draw(img)
    draw.text((5,5), text, fill=(255,255,255))
    img.save(output_path)

def sequential_process(input_dir='images_dataset', output_dir='output_seq'):
    start = time.perf_counter()
    total = 0
    for cls in os.listdir(input_dir):
        src_path = os.path.join(input_dir, cls)
        if not os.path.isdir(src_path):
            continue
        dst_path = os.path.join(output_dir, cls)
        os.makedirs(dst_path, exist_ok=True)
        for file in os.listdir(src_path):
            if file.lower().endswith(('.jpg','.jpeg','.png')):
                src = os.path.join(src_path, file)
                dst = os.path.join(dst_path, file)
                add_watermark(src, dst)
                total += 1
    end = time.perf_counter()
    duration = end - start
    print(f"Seq processing done")
    print(f"Processed {total} images in {duration:.2f} seconds")
    return duration

if __name__ == "__main__":
    sequential_process()
