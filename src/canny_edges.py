import cv2
import numpy as np
import os
import glob

def apply_canny_with_mask(orig_path, mask_path, output_path):
    """Tìm biên Canny trên ảnh gốc và dùng mask HSV để chỉ giữ lại vết nứt bên trong gỗ."""
    if not os.path.exists(orig_path) or not os.path.exists(mask_path):
        print("Lỗi: Thiếu file đầu vào (Ảnh gốc hoặc Mask).")
        return

    orig = cv2.imread(orig_path)
    gray = cv2.cvtColor(orig, cv2.COLOR_BGR2GRAY)
    mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)
    if gray is None or mask is None:
        print("Lỗi: Không thể đọc ảnh.")
        return

    # Tìm biên Canny
    edges = cv2.Canny(gray, 50, 150)

    # Co mặt nạ (loại bỏ viền ngoài khối gỗ)
    kernel = np.ones((9, 9), np.uint8)
    eroded_mask = cv2.erode(mask, kernel, iterations=1)

    # Lọc giữ lại biên Canny nằm gọn bên trong mặt nạ
    masked_edges = cv2.bitwise_and(edges, edges, mask=eroded_mask)
    cv2.imwrite(output_path, masked_edges)

if __name__ == "__main__":
    orig_dir = 'data'
    mask_dir = 'output/2_hsv_mask_output'
    output_dir = 'output/3_canny_output'
    os.makedirs(output_dir, exist_ok=True)
    
    image_paths = glob.glob(os.path.join(orig_dir, '**', '*.bmp'), recursive=True)
    
    if not image_paths:
        print(f"Cảnh báo: Không có file .bmp trong '{orig_dir}'")
    else:
        print(f"Đang xử lý {len(image_paths)} ảnh (Canny Edges)...")
        for orig_path in image_paths:
            filename = os.path.relpath(orig_path, orig_dir)
            out_path = os.path.join(output_dir, filename)
            os.makedirs(os.path.dirname(out_path), exist_ok=True)
            
            apply_canny_with_mask(orig_path, os.path.join(mask_dir, filename), out_path)
        print(f"Hoàn tất: Lưu {len(image_paths)} ảnh vào '{output_dir}'")
