import cv2
import numpy as np
import os
import glob

def separate_planks_by_edges(mask_path, edges_path, output_path):
    """Cắt rời các thanh gỗ dính liền trên mask bằng đường biên Canny đã xử lý."""
    if not os.path.exists(mask_path) or not os.path.exists(edges_path):
        print("Lỗi: Thiếu file đầu vào (Mask hoặc Canny Edges).")
        return

    mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)
    edges = cv2.imread(edges_path, cv2.IMREAD_GRAYSCALE)
    
    # Mở rộng vết nứt thành lưỡi cắt dày
    edges_dilated = cv2.dilate(edges, np.ones((3, 3), np.uint8), iterations=1)
    
    # Cắt mask và bào mòn để làm đứt triệt để liên kết thừa
    sliced_mask = cv2.bitwise_and(mask, cv2.bitwise_not(edges_dilated))
    sliced_mask = cv2.erode(sliced_mask, np.ones((3, 3), np.uint8), iterations=2)
    
    cv2.imwrite(output_path, sliced_mask)

if __name__ == "__main__":
    mask_dir = 'output/2_hsv_mask_output'
    edges_dir = 'output/3_canny_output'
    output_dir = 'output/4_separated_planks_output'
    os.makedirs(output_dir, exist_ok=True)
    
    image_paths = glob.glob(os.path.join(mask_dir, '**', '*.bmp'), recursive=True)
    
    if not image_paths:
        print(f"Cảnh báo: Không có file .bmp trong '{mask_dir}'")
    else:
        print(f"Đang xử lý {len(image_paths)} ảnh (Morphological Splitting)...")
        for mask_path in image_paths:
            filename = os.path.relpath(mask_path, mask_dir)
            out_path = os.path.join(output_dir, filename)
            os.makedirs(os.path.dirname(out_path), exist_ok=True)
            
            separate_planks_by_edges(mask_path, os.path.join(edges_dir, filename), out_path)
        print(f"Hoàn tất: Lưu {len(image_paths)} ảnh vào '{output_dir}'")
