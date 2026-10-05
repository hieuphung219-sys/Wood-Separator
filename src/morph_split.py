import cv2
import numpy as np
import os
import glob

def separate_planks_by_edges(mask_path, orig_image_path, output_path):
    """
    Sử dụng đường viền thực tế (Canny) từ ảnh gốc để 'cắt' khối mask đặc 
    thành các thanh gỗ riêng biệt.
    Phương pháp này giải quyết triệt để vấn đề thanh gỗ lộn xộn hoặc dính chặt
    mà không cần tính góc xoay hay dùng que co (kernel).
    """
    if not os.path.exists(mask_path):
        print(f"Loi: Khong tim thay {mask_path}")
        return
    if not os.path.exists(orig_image_path):
        print(f"Loi: Khong tim thay {orig_image_path}")
        return

    # 1. Đọc ảnh HSV Mask
    mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)
    
    # 2. Đọc ảnh màu gốc và tìm đường viền thực tế
    orig = cv2.imread(orig_image_path)
    gray = cv2.cvtColor(orig, cv2.COLOR_BGR2GRAY)
    
    # Tìm cạnh (vết nứt, ranh giới giữa các thanh gỗ)
    edges = cv2.Canny(gray, 50, 150)
    
    # Làm cho vết cắt dày lên một chút để chắc chắn cắt đứt
    edges_dilated = cv2.dilate(edges, np.ones((3, 3), np.uint8), iterations=1)
    
    # 3. CẮT MASK BẰNG VẾT NỨT: Loại bỏ các điểm trên mask trùng với viền Canny
    sliced_mask = cv2.bitwise_and(mask, cv2.bitwise_not(edges_dilated))
    
    # Co nhẹ để làm rụng các liên kết mỏng còn sót lại
    sliced_mask = cv2.erode(sliced_mask, np.ones((3, 3), np.uint8), iterations=2)
    
    # 4. Lưu mask đã được cắt đứt
    cv2.imwrite(output_path, sliced_mask)


if __name__ == "__main__":
    mask_dir = 'output/2_hsv_mask_output'
    orig_dir = 'data'
    output_dir = 'output/5_separated_planks_output'
    
    os.makedirs(output_dir, exist_ok=True)
    
    image_paths = glob.glob(os.path.join(mask_dir, '**', '*.bmp'), recursive=True)
    
    if not image_paths:
        print(f"Khong tim thay file .bmp nao trong thu muc '{mask_dir}'")
    else:
        print(f"Tim thay {len(image_paths)} anh. Bat dau tach go bang Canny Slicing...")
        
        for mask_path in image_paths:
            filename = os.path.relpath(mask_path, mask_dir)
            orig_path = os.path.join(orig_dir, filename)
            out_path = os.path.join(output_dir, filename)
            
            os.makedirs(os.path.dirname(out_path), exist_ok=True)
            separate_planks_by_edges(mask_path, orig_path, out_path)
            
        print(f"Da xu ly xong va luu toan bo {len(image_paths)} anh vao thu muc: {output_dir}/")
