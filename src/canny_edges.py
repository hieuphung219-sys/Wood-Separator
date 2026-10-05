import cv2
import os

def apply_canny_with_mask(gray_path, mask_path, output_path):
    """
    Áp dụng Canny Edge Detection lên ảnh xám, sau đó dùng mặt nạ để chỉ 
    lọc ra và giữ lại các đường biên (edges) nằm trong vùng mảng gỗ.
    """
    if not os.path.exists(gray_path) or not os.path.exists(mask_path):
        print("Lỗi: Không tìm thấy file đầu vào.")
        return

    # Đọc ảnh xám (ảnh sau khi làm mờ) và ảnh mặt nạ (ảnh Otsu)
    gray = cv2.imread(gray_path, cv2.IMREAD_GRAYSCALE)
    mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)

    if gray is None or mask is None:
        print("Lỗi: Không thể đọc ảnh.")
        return

    # Thực hiện Canny Edge Detection trên toàn bộ ảnh xám
    # Ngưỡng dưới 50, ngưỡng trên 150 (có thể tinh chỉnh lại nếu muốn biên nhạy/kém nhạy hơn)
    edges = cv2.Canny(gray, 50, 150)

    # Xóa viền ngoài của khúc gỗ bằng cách Erode (co lại) mask
    # Điều này giúp loại bỏ các đường viền dọc/ngang ở mép cục gỗ gây nhiễu góc Hough
    import numpy as np
    kernel = np.ones((9, 9), np.uint8)
    eroded_mask = cv2.erode(mask, kernel, iterations=1)

    # Dùng mặt nạ đã được co lại đè lên kết quả Canny:
    # Chỉ những nét biên nào nằm sâu trong vùng gỗ mới được giữ lại
    masked_edges = cv2.bitwise_and(edges, edges, mask=eroded_mask)

    # Lưu ảnh kết quả
    cv2.imwrite(output_path, masked_edges)

if __name__ == "__main__":
    import glob
    
    gray_dir = 'output/1_gaussian_blur_output'
    mask_dir = 'output/2_hsv_mask_output'
    output_dir = 'output/3_canny_output'
    
    os.makedirs(output_dir, exist_ok=True)
    
    image_paths = glob.glob(os.path.join(gray_dir, '**', '*.bmp'), recursive=True)
    
    if not image_paths:
        print(f"Khong tim thay file .bmp nao trong thu muc '{gray_dir}'")
    else:
        print(f"Tim thay {len(image_paths)} anh. Bat dau xu ly hang loat Canny...")
        
        for gray_path in image_paths:
            filename = os.path.relpath(gray_path, gray_dir)
            mask_path = os.path.join(mask_dir, filename)
            out_path = os.path.join(output_dir, filename)
            os.makedirs(os.path.dirname(out_path), exist_ok=True)
            
            apply_canny_with_mask(gray_path, mask_path, out_path)
            
        print(f"Da xu ly xong va luu toan bo {len(image_paths)} anh vao thu muc: {output_dir}/")
