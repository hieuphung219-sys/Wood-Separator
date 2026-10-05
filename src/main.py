import subprocess
import sys
import time

# Hỗ trợ in tiếng Việt trên Windows Console (tránh lỗi UnicodeEncodeError)
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding='utf-8')

def run_step(script_name):
    print(f"\n{'='*50}")
    print(f"Bắt đầu chạy bước: {script_name}")
    print(f"{'='*50}")
    start_time = time.time()
    
    # Chạy script bằng trình thông dịch Python hiện tại
    result = subprocess.run([sys.executable, script_name])
    
    end_time = time.time()
    if result.returncode == 0:
        print(f"Hoàn thành {script_name} trong {end_time - start_time:.2f} giây.\n")
    else:
        print(f"LỖI: Tiến trình thất bại khi chạy {script_name}! (Mã lỗi: {result.returncode})")
        sys.exit(result.returncode)

def main():
    # Danh sách các bước trong pipeline xử lý ảnh theo đúng thứ tự
    pipeline_steps = [
        "src/gaussian_blur.py",
        "src/hsv_color_mask.py",
        "src/canny_edges.py",
        "src/morph_split.py",      # Lưu ý: morph_split.py tự động gọi hough_lines.py bên trong
        "src/draw_rotated_rects.py"
    ]
    
    total_start = time.time()
    print("BẮT ĐẦU QUÁ TRÌNH PHÂN TÁCH GỖ TỰ ĐỘNG...")
    
    for step in pipeline_steps:
        run_step(step)
        
    total_end = time.time()
    print(f"{'='*50}")
    print(f"XỬ LÝ THÀNH CÔNG TOÀN BỘ QUÁ TRÌNH (PIPELINE)!")
    print(f"Tổng thời gian chạy: {total_end - total_start:.2f} giây.")
    print("Vui lòng kiểm tra kết quả cuối cùng tại thư mục: output/6_rotated_rects_output/")
    print(f"{'='*50}")

if __name__ == "__main__":
    main()
