import cv2
import numpy as np
import os
import glob

def hsv_color_mask(blurred_color_path, output_path):
    """
    Tách nền bằng phương pháp dải màu HSV (Vàng - Nâu).
    Nhận vào ảnh màu đã làm mờ và trả về binary mask.
    """
    if not os.path.exists(blurred_color_path):
        print(f"Loi: Khong tim thay file {blurred_color_path}")
        return

    img_color = cv2.imread(blurred_color_path, cv2.IMREAD_COLOR)
    if img_color is None:
        print(f"Loi: Khong the doc anh {blurred_color_path}")
        return

    H, W, _ = img_color.shape

    # Chuyển đổi sang không gian màu HSV
    hsv = cv2.cvtColor(img_color, cv2.COLOR_BGR2HSV)

    # Lọc dải màu Gỗ (Vàng - Nâu) chặt chẽ hơn để loại bỏ nhiễu nền
    lower_wood = np.array([10, 50, 50])
    upper_wood = np.array([30, 255, 255])
    
    mask = cv2.inRange(hsv, lower_wood, upper_wood)

    # Xóa nhiễu nhỏ (Morphological Open) và lấp lỗ hổng (Close)
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

    # Lọc các mảng màu trắng: Giữ lại các mảng lớn hơn 5000 pixel
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    final_mask = np.zeros((H, W), dtype=np.uint8)
    for cnt in contours:
        if cv2.contourArea(cnt) > 5000:
            cv2.drawContours(final_mask, [cnt], -1, 255, thickness=cv2.FILLED)

    cv2.imwrite(output_path, final_mask)


if __name__ == "__main__":
    input_dir = 'output/1_gaussian_blur_output'
    output_dir = 'output/2_otsu_output' # Vẫn giữ tên thư mục để không phá vỡ pipeline

    os.makedirs(output_dir, exist_ok=True)

    image_paths = glob.glob(os.path.join(input_dir, '**', '*.bmp'), recursive=True)

    if not image_paths:
        print(f"Khong tim thay file .bmp nao trong thu muc '{input_dir}'")
    else:
        print(f"Tim thay {len(image_paths)} anh. Bat dau xu ly tach nen bang mau HSV...")

        for img_path in image_paths:
            filename = os.path.relpath(img_path, input_dir)
            out_path = os.path.join(output_dir, filename)
            os.makedirs(os.path.dirname(out_path), exist_ok=True)

            hsv_color_mask(img_path, out_path)

        print(f"Da xu ly xong va luu toan bo {len(image_paths)} anh vao thu muc: {output_dir}/")
