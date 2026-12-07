import cv2
import os
import glob
import time

# --- Cấu hình ---
# Đổi các đường dẫn này cho phù hợp với dự án của bạn
# Đảm bảo bạn đã tạo thư mục 'raw_videos' và đặt video vào 'raw_videos/FAKE' hoặc 'raw_videos/REAL'
INPUT_VIDEO_ROOT = 'raw_video'  
OUTPUT_DATA_ROOT = 'data/train'  
FRAMES_PER_SECOND = 1           # Tần suất trích xuất: 1 khung hình/giây (1 ảnh mỗi giây)

# Tạo các thư mục cần thiết
for folder in ['FAKE', 'REAL']:
    os.makedirs(os.path.join(INPUT_VIDEO_ROOT, folder), exist_ok=True)
    os.makedirs(os.path.join(OUTPUT_DATA_ROOT, folder), exist_ok=True)

print("Đảm bảo các video của bạn đã nằm trong thư mục 'raw_videos/FAKE' và 'raw_videos/REAL'")
time.sleep(2)

def extract_frames_from_dir(video_path, output_frame_dir, fps_extract):
    """Trích xuất khung hình từ tất cả video trong một thư mục."""
    
    # Tìm tất cả các file video phổ biến trong thư mục
    video_files = glob.glob(os.path.join(video_path, '*.[mM][pP]4')) + \
                  glob.glob(os.path.join(video_path, '*.[aA][vV][iI]')) + \
                  glob.glob(os.path.join(video_path, '*.[mM][oO][vV]'))

    if not video_files:
        print(f"\tKhông tìm thấy video nào trong {video_path}. Bỏ qua.")
        return 0

    os.makedirs(output_frame_dir, exist_ok=True)
    frame_count_total = 0

    for video_file in video_files:
        cap = cv2.VideoCapture(video_file)
        if not cap.isOpened():
            print(f"\tLỗi: Không mở được video {video_file}")
            continue

        # Lấy thông tin về video
        fps_video = cap.get(cv2.CAP_PROP_FPS) # Tốc độ khung hình của video gốc
        if fps_video <= 0: fps_video = 30 # Giá trị mặc định nếu không xác định
        
        frame_interval = int(fps_video / fps_extract) # Số khung hình cần bỏ qua
        if frame_interval < 5: frame_interval = 1 # Ít nhất phải lấy mỗi khung hình

        video_name = os.path.basename(video_file).split('.')[0]
        frame_count = 0
        current_frame_index = 0

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
            
            # Kiểm tra xem có cần lấy khung hình này không
            if current_frame_index % frame_interval == 0:
                # Tạo tên file ảnh
                frame_filename = f"{video_name}_f{frame_count}.jpg"
                output_path = os.path.join(output_frame_dir, frame_filename)
                
                # Lưu khung hình
                cv2.imwrite(output_path, frame)
                frame_count += 1
            
            current_frame_index += 1

        cap.release()
        frame_count_total += frame_count
        print(f"\tĐã xử lý video: {video_name}. Trích xuất được {frame_count} ảnh.")

    print(f"Tổng cộng đã trích xuất {frame_count_total} ảnh vào thư mục {output_frame_dir}")
    return frame_count_total

# --- Chạy quá trình trích xuất ---

print("\n--- Bắt đầu trích xuất Khung hình FAKE ---")
fake_videos_path = os.path.join(INPUT_VIDEO_ROOT, 'FAKE')
fake_frames_path = os.path.join(OUTPUT_DATA_ROOT, 'FAKE')
extract_frames_from_dir(fake_videos_path, fake_frames_path, FRAMES_PER_SECOND)

print("\n--- Bắt đầu trích xuất Khung hình REAL ---")
real_videos_path = os.path.join(INPUT_VIDEO_ROOT, 'REAL')
real_frames_path = os.path.join(OUTPUT_DATA_ROOT, 'REAL')
extract_frames_from_dir(real_videos_path, real_frames_path, FRAMES_PER_SECOND)

print("\n Hoàn tất quá trình chuẩn bị dữ liệu.")
print(f"Bây giờ bạn có thể chạy: python train_model.py")