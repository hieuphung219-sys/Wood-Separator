import cv2
import os

def apply_gaussian_blur(input_path, output_path, kernel_size=(15, 15)):
    """
    Đọc ảnh màu và làm mịn bằng Gaussian Blur để giảm nhiễu trước khi bóc tách màu (HSV).
    
    :param input_path: Đường dẫn ảnh đầu vào
    :param output_path: Đường dẫn để lưu ảnh đầu ra
    :param kernel_size: Kích thước kernel của Gaussian Blur (phải là số lẻ)
    """
    if not os.path.exists(input_path):
        print(f"Lỗi: Không tìm thấy file {input_path}")
        return

    # Đọc ảnh màu (BGR)
    img_color = cv2.imread(input_path, cv2.IMREAD_COLOR)
    
    if img_color is None:
        print("Lỗi: Không thể đọc ảnh. Vui lòng kiểm tra lại định dạng file.")
        return

    # Áp dụng bộ lọc Gaussian blur trên ảnh màu
    blurred = cv2.GaussianBlur(img_color, kernel_size, 0)

    # Lưu ảnh kết quả
    cv2.imwrite(output_path, blurred)

if __name__ == "__main__":
    import glob
    
    # Thư mục chứa ảnh gốc và thư mục lưu ảnh đầu ra
    input_dir = 'data'
    output_dir = 'output/1_gaussian_blur_output'
    
    # Tạo thư mục xuất nếu nó chưa tồn tại
    os.makedirs(output_dir, exist_ok=True)
    
    # Lấy danh sách tất cả các file .bmp trong thư mục
    image_paths = glob.glob(os.path.join(input_dir, '**', '*.bmp'), recursive=True)
    
    if not image_paths:
        print(f"Khong tim thay file .bmp nao trong thu muc '{input_dir}'")
    else:
        print(f"Tim thay {len(image_paths)} anh. Bat dau xu ly hang loat...")
        
        for img_path in image_paths:
            filename = os.path.relpath(img_path, input_dir)
            out_path = os.path.join(output_dir, filename)
            os.makedirs(os.path.dirname(out_path), exist_ok=True)
            
            # Thực thi hàm làm mờ cho từng ảnh
            apply_gaussian_blur(img_path, out_path, kernel_size=(15, 15))
            
        print(f"Da xu ly xong va luu toan bo {len(image_paths)} anh vao thu muc: {output_dir}/")
