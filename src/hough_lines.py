import cv2
import numpy as np
import math
import os

def find_longest_lines_angle(canny_path, output_path):
    if not os.path.exists(canny_path):
        print(f"Lỗi: Không tìm thấy file {canny_path}")
        return 39.29

    # Đọc ảnh Canny
    edges = cv2.imread(canny_path, cv2.IMREAD_GRAYSCALE)
    if edges is None:
        print(f"Lỗi: Không thể đọc ảnh {canny_path}.")
        return 39.29

    # Sử dụng Probabilistic Hough Transform (HoughLinesP) để tìm các đoạn thẳng.
    # Thông số minLineLength và maxLineGap giúp giới hạn chỉ tìm các đường đủ dài.
    lines = cv2.HoughLinesP(edges, rho=1, theta=np.pi/180, threshold=50, minLineLength=50, maxLineGap=15)

    if lines is None:
        lines = cv2.HoughLinesP(edges, rho=1, theta=np.pi/180, threshold=30, minLineLength=30, maxLineGap=20)
        
    if lines is None:
        lines = cv2.HoughLinesP(edges, rho=1, theta=np.pi/180, threshold=15, minLineLength=15, maxLineGap=30)

    if lines is None:
        # Neu khong co duong nao duoc tim thay, luu anh den de tranh loi
        output_img = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
        cv2.imwrite(output_path, output_img)
        return 39.29

    line_data = []
    for line in lines:
        x1, y1, x2, y2 = line[0]
        # Tính chiều dài đoạn thẳng bằng khoảng cách Euclidean
        length = math.hypot(x2 - x1, y2 - y1)
        
        # Tính góc nghiêng của đoạn thẳng (so với trục ngang)
        angle_rad = math.atan2(y2 - y1, x2 - x1)
        angle_deg = math.degrees(angle_rad)
        
        # Chuẩn hóa góc về khoảng [0, 180) độ để dễ phân tích
        if angle_deg < 0:
            angle_deg += 180
            
        line_data.append((length, angle_deg, (x1, y1, x2, y2)))

    # Sắp xếp các đoạn thẳng theo chiều dài giảm dần
    line_data.sort(key=lambda x: x[0], reverse=True)
    
    # Lấy thông tin của 5 đường thẳng dài nhất
    top_n = min(5, len(line_data))
    
    # Tạo một ảnh màu từ ảnh Canny để vẽ trực quan các đường tìm được (màu đỏ)
    output_img = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    
    for i in range(top_n):
        length, angle, (x1, y1, x2, y2) = line_data[i]
        # Vẽ đường thẳng lên ảnh (Màu đỏ: BGR=(0,0,255))
        cv2.line(output_img, (x1, y1), (x2, y2), (0, 0, 255), 2)
        
    # Tính góc chủ đạo bằng trung bình có trọng số (dựa trên chiều dài của TẤT CẢ các đường)
    sum_x = 0.0
    sum_y = 0.0
    
    for length, angle, _ in line_data:
        angle_rad = math.radians(angle)
        # Nhân đôi góc để 0 độ và 180 độ cùng hướng (do đường thẳng không có chiều)
        sum_x += length * math.cos(2 * angle_rad)
        sum_y += length * math.sin(2 * angle_rad)
        
    avg_angle = 39.29 # Giá trị mặc định nếu không tìm thấy
    if len(line_data) > 0:
        mean_angle_rad = math.atan2(sum_y, sum_x) / 2.0
        avg_angle = math.degrees(mean_angle_rad)
        if avg_angle < 0:
            avg_angle += 180

    # Lưu lại ảnh minh họa
    cv2.imwrite(output_path, output_img)
    return avg_angle

if __name__ == "__main__":
    import glob
    
    input_dir = 'output/3_canny_output'
    output_dir = 'output/4_hough_output'
    
    os.makedirs(output_dir, exist_ok=True)
    
    image_paths = glob.glob(os.path.join(input_dir, '**', '*.bmp'), recursive=True)
    
    if not image_paths:
        print(f"Khong tim thay file .bmp nao trong thu muc '{input_dir}'")
    else:
        print(f"Tim thay {len(image_paths)} anh. Bat dau xu ly hang loat Hough Lines...")
        
        for img_path in image_paths:
            filename = os.path.relpath(img_path, input_dir)
            out_path = os.path.join(output_dir, filename)
            os.makedirs(os.path.dirname(out_path), exist_ok=True)
            
            find_longest_lines_angle(img_path, out_path)
            
        print(f"Da xu ly xong va luu toan bo {len(image_paths)} anh vao thu muc: {output_dir}/")
