import cv2
import os
import glob

def apply_gaussian_blur(input_path, output_path, kernel_size=(15, 15)):
    """Áp dụng bộ lọc Gaussian Blur để khử nhiễu ảnh trước khi tách màu."""
    if not os.path.exists(input_path):
        print(f"Lỗi: Không tìm thấy {input_path}")
        return

    img_color = cv2.imread(input_path, cv2.IMREAD_COLOR)
    if img_color is None:
        print(f"Lỗi: Không thể đọc {input_path}")
        return

    blurred = cv2.GaussianBlur(img_color, kernel_size, 0)
    cv2.imwrite(output_path, blurred)

if __name__ == "__main__":
    input_dir = 'data'
    output_dir = 'output/1_gaussian_blur_output'
    os.makedirs(output_dir, exist_ok=True)
    
    image_paths = glob.glob(os.path.join(input_dir, '**', '*.bmp'), recursive=True)
    
    if not image_paths:
        print(f"Cảnh báo: Không có file .bmp trong '{input_dir}'")
    else:
        print(f"Đang xử lý {len(image_paths)} ảnh (Gaussian Blur)...")
        for img_path in image_paths:
            out_path = os.path.join(output_dir, os.path.relpath(img_path, input_dir))
            os.makedirs(os.path.dirname(out_path), exist_ok=True)
            apply_gaussian_blur(img_path, out_path)
        print(f"Hoàn tất: Lưu {len(image_paths)} ảnh vào '{output_dir}'")
