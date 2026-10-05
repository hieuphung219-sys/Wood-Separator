# Wood Separator

Dự án này là một hệ thống (pipeline) xử lý ảnh tự động nhằm phát hiện và phân tách các khối gỗ/thanh gỗ trong ảnh. Hệ thống áp dụng các kỹ thuật thị giác máy tính với OpenCV để giải quyết bài toán nhận diện và định vị đối tượng.

## Cấu trúc thư mục

- `src/`: Chứa mã nguồn Python cho các bước xử lý ảnh.
- `data/`: Thư mục lưu trữ ảnh đầu vào. (Đã được cấu hình bỏ qua trên Git để tối ưu dung lượng)
- `output/`: Thư mục chứa các hình ảnh kết quả qua từng công đoạn xử lý.
- `Bao_cao/`: Tài liệu và báo cáo liên quan đến dự án. (Không đẩy lên Git)

## Các bước xử lý (Pipeline)

Hệ thống thực hiện xử lý ảnh theo các bước tuần tự như sau:

1. **Gaussian Blur** (`src/gaussian_blur.py`): Làm mờ ảnh để khử nhiễu (noise) trước khi phân tích.
2. **HSV Color Masking** (`src/hsv_color_mask.py`): Nhị phân hóa ảnh bằng phương pháp lọc dải màu HSV (Vàng - Nâu) để tách biệt các thanh gỗ khỏi phông nền.
3. **Canny Edges** (`src/canny_edges.py`): Phát hiện biên cạnh (edges) của gỗ bằng thuật toán Canny.
4. **Morphology & Hough Lines** (`src/morph_split.py` & `src/hough_lines.py`): Sử dụng các phép toán hình thái học kết hợp thuật toán biến đổi Hough để phân tách các thanh gỗ bị dính liền nhau.
5. **Bounding Boxes** (`src/draw_rotated_rects.py`): Tìm viền (contours) và vẽ các hình chữ nhật có góc xoay phù hợp để bao quanh từng thanh gỗ được tách ra.

## Hướng dẫn cài đặt & sử dụng

### 1. Yêu cầu (Prerequisites)

Hãy đảm bảo bạn đã cài đặt Python 3.x trên hệ thống. 
Cài đặt các thư viện cần thiết thông qua pip:

```bash
pip install opencv-python numpy
```

### 2. Khởi chạy hệ thống

Bạn có thể chạy toàn bộ các bước xử lý trên tự động bằng cách gọi file `main.py` từ thư mục gốc của dự án:

```bash
python src/main.py
```

### 3. Xem kết quả

Mọi ảnh kết quả trung gian sau mỗi bước xử lý sẽ được lưu trong thư mục `output/`.
Ảnh kết quả cuối cùng (các thanh gỗ đã được khoanh vùng) sẽ nằm tại thư mục: `output/6_rotated_rects_output/`.
