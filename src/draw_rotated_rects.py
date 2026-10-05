import cv2
import numpy as np
import os
import glob

def draw_rotated_rectangles(mask_path, color_img_path, output_path):
    """Tính toán Rotated Rectangles từ mask đã tách và vẽ lên ảnh gốc."""
    if not os.path.exists(mask_path) or not os.path.exists(color_img_path):
        print("Lỗi: Thiếu file đầu vào (Mask tách rời hoặc Ảnh gốc).")
        return

    mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)
    color_img = cv2.imread(color_img_path)
    
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # Lọc contour lớn (loại bỏ nhiễu)
    valid_cnts = [c for c in contours if cv2.contourArea(c) > 10000]
    valid_cnts.sort(key=cv2.contourArea, reverse=True)
    
    colors = [(0, 0, 255), (0, 255, 0), (255, 0, 0), (0, 255, 255), (255, 0, 255)]
    
    for i, c in enumerate(valid_cnts):
        (cx, cy), (w, h), angle = cv2.minAreaRect(c)
        
        # Bù lại kích thước bị hụt do thao tác Erode trước đó
        rect = ((cx, cy), (w + 6, h + 6), angle)
        box = np.int32(cv2.boxPoints(rect))
        
        color = colors[i % len(colors)]
        cv2.drawContours(color_img, [box], 0, color, 3)
        cv2.putText(color_img, f"Block {i+1}", (int(cx) - 50, int(cy)), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, color, 3, cv2.LINE_AA)

    cv2.imwrite(output_path, color_img)

if __name__ == "__main__":
    mask_dir = "output/4_separated_planks_output"
    color_dir = "data"
    output_dir = "output/5_rotated_rects_output"
    os.makedirs(output_dir, exist_ok=True)
    
    image_paths = glob.glob(os.path.join(mask_dir, '**', '*.bmp'), recursive=True)
    
    if not image_paths:
        print(f"Cảnh báo: Không có file .bmp trong '{mask_dir}'")
    else:
        print(f"Đang vẽ bounding box cho {len(image_paths)} ảnh (Rotated Rectangles)...")
        for mask_path in image_paths:
            filename = os.path.relpath(mask_path, mask_dir)
            out_path = os.path.join(output_dir, filename)
            os.makedirs(os.path.dirname(out_path), exist_ok=True)
            
            draw_rotated_rectangles(mask_path, os.path.join(color_dir, filename), out_path)
        print(f"Hoàn tất: Lưu {len(image_paths)} ảnh vào '{output_dir}'")
