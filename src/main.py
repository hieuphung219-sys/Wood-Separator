import subprocess
import sys
import time
import os

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding='utf-8')

def run_step(script_name, env):
    """Thực thi một bước trong pipeline và ghi nhận thời gian."""
    print(f"--- Đang chạy: {script_name} ---")
    start_time = time.time()
    
    result = subprocess.run([sys.executable, script_name], env=env)
    
    if result.returncode == 0:
        print(f"-> Hoàn thành trong {time.time() - start_time:.2f}s.\n")
    else:
        print(f"-> LỖI: Tiến trình thất bại (Mã: {result.returncode})")
        sys.exit(result.returncode)

def main():
    pipeline_steps = [
        "src/gaussian_blur.py",
        "src/hsv_color_mask.py",
        "src/canny_edges.py",
        "src/morph_split.py",
        "src/draw_rotated_rects.py"
    ]
    
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    
    print("\n[BẮT ĐẦU PIPELINE PHÂN TÁCH GỖ]")
    print("===================================")
    total_start = time.time()
    
    for step in pipeline_steps:
        run_step(step, env)
        
    print("===================================")
    print(f"[HOÀN TẤT] Tổng thời gian: {time.time() - total_start:.2f}s.")
    print("Kết quả lưu tại: output/6_rotated_rects_output/\n")

if __name__ == "__main__":
    main()
