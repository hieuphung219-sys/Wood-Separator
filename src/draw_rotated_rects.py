import cv2
import numpy as np
import os
import glob

def draw_rotated_rectangles(mask_path, color_img_path, output_path):
    """
    Trích xuất đường viền từ ảnh mask đã cắt (5_separated_planks.bmp), 
    tính toán Rotated Rectangle và vẽ đè lên ảnh màu gốc.
    """
    if not os.path.exists(mask_path):
        print(f"Loi: Khong tim thay {mask_path}")
        return
    if not os.path.exists(color_img_path):
        print(f"Loi: Khong tim thay {color_img_path}")
        return

    mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)
    color_img = cv2.imread(color_img_path)
    
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # Lọc các contours có diện tích đủ lớn (lớn hơn 10000 pixel) để loại bỏ nhiễu
    valid_cnts = [c for c in contours if cv2.contourArea(c) > 10000]
    # Sắp xếp từ lớn đến bé
    valid_cnts = sorted(valid_cnts, key=cv2.contourArea, reverse=True)
    
    colors = [(0, 0, 255), (0, 255, 0), (255, 0, 0), (0, 255, 255), (255, 0, 255)]
    
    for i, c in enumerate(valid_cnts):
        rect = cv2.minAreaRect(c)
        (cx, cy), (w, h), angle = rect
        
        # Bù lại 6 pixel do đã dùng erode(iterations=2) và vết cắt Canny
        w += 6
        h += 6
        rect = ((cx, cy), (w, h), angle)
        
        box = cv2.boxPoints(rect)
        box = np.int32(box) 
        
        color = colors[i % len(colors)]
        cv2.drawContours(color_img, [box], 0, color, 3)
        
        center = (int(cx), int(cy))
        cv2.putText(color_img, f"Block {i+1}", (center[0] - 50, center[1]), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, color, 3, cv2.LINE_AA)

    cv2.imwrite(output_path, color_img)

if __name__ == "__main__":
    mask_dir = "output/5_separated_planks_output"
    color_dir = "data"
    output_dir = "output/6_rotated_rects_output"
    
    os.makedirs(output_dir, exist_ok=True)
    
    image_paths = glob.glob(os.path.join(mask_dir, '**', '*.bmp'), recursive=True)
    
    if not image_paths:
        print(f"Khong tim thay file .bmp nao trong thu muc '{mask_dir}'")
    else:
        print(f"Tim thay {len(image_paths)} anh. Bat dau ve Rotated Rectangles hang loat...")
        
        for mask_path in image_paths:
            filename = os.path.relpath(mask_path, mask_dir)
            color_path = os.path.join(color_dir, filename)
            out_path = os.path.join(output_dir, filename)
            
            os.makedirs(os.path.dirname(out_path), exist_ok=True)
            draw_rotated_rectangles(mask_path, color_path, out_path)
            
        print(f"Da xu ly xong va luu toan bo {len(image_paths)} anh vao thu muc: {output_dir}/")
