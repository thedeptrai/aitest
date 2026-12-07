import os
from flask import Flask, render_template, request, jsonify
import cv2
import numpy as np
import tensorflow as tf
from werkzeug.utils import secure_filename

# --- 1. Cấu hình Ứng dụng và Đường dẫn ---
app = Flask(__name__)
UPLOAD_FOLDER = 'uploads' 
MODEL_PATH = 'model/deepfake_detector_model.h5' 
IMG_SIZE = (128, 128) # Phải khớp với kích thước dùng để huấn luyện

# Tạo thư mục nếu chưa tồn tại
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# 2. Tải Mô hình AI
model = None
try:
    model = tf.keras.models.load_model(MODEL_PATH)
    print(" Mô hình AI đã tải thành công.")
except Exception as e:
    print(f" LỖI TẢI MÔ HÌNH: Hãy đảm bảo bạn đã chạy train_model.py. Lỗi: {e}")

# --- 3. Logic Xử lý Video và Nhận diện AI ---

def analyze_video(video_path):
    """Xử lý video, trích xuất khung hình và dự đoán bằng mô hình."""
    if model is None:
        return 0.5 

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print("Lỗi: Không thể mở tệp video.")
        return 0.5

    FRAME_SKIP = 10  # Xử lý 1 khung hình sau mỗi 10 khung
    predictions = []
    frame_count = 0
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        if frame_count % FRAME_SKIP == 0:
            try:
                # Tiền xử lý khung hình (phải khớp với quá trình huấn luyện)
                frame_resized = cv2.resize(frame, IMG_SIZE)
                # Chuẩn hóa (0-1) và thêm chiều batch
                input_data = np.expand_dims(frame_resized / 255.0, axis=0) 
                
                # Dự đoán (Mô hình sẽ trả về xác suất lớp 1 (FAKE))
                prediction = model.predict(input_data, verbose=0)[0][0] 
                predictions.append(prediction)
            
            except Exception as e:
                print(f"Lỗi xử lý khung hình: {e}")

        frame_count += 1

    cap.release()
    
    if not predictions:
        return 0.5 

    # Trả về xác suất trung bình video là FAKE
    return np.mean(predictions) 

# --- 4. Các Route (API Endpoints) ---

@app.route('/')
def index():
    """Route cho trang giao diện chính."""
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    """Route nhận video, phân tích và trả về kết quả."""
    if 'video_file' not in request.files:
        return jsonify({'error': 'Không tìm thấy tệp video'}), 400

    file = request.files['video_file']

    if file.filename == '':
        return jsonify({'error': 'Chưa chọn tệp nào'}), 400

    filepath = None
    try:
        # 1. Lưu tệp an toàn
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        # 2. Phân tích video
        # avg_prob là xác suất video là FAKE (0 đến 1)
        avg_prob = analyze_video(filepath) 
        probability = float(round(avg_prob * 100, 2)) 
        
        # 3. Phân loại kết quả
        if probability >= 60:
            result = "GIẢ (AI/Deepfake)"
            message = "Video có khả năng cao được tạo bởi AI."
        elif probability <= 40:
            result = "THẬT (Gốc)"
            message = "Video có khả năng là video gốc."
        else:
            result = "KHÔNG CHẮC CHẮN"
            message = "Kết quả không rõ ràng, cần kiểm tra thủ công."

        return jsonify({
            'success': True,
            'filename': filename,
            'result': result,
            'probability': probability,
            'message': message
        })
    
    except Exception as e:
        print(f"Lỗi phân tích: {e}")
        return jsonify({'error': f'Lỗi server trong quá trình phân tích: {e}'}), 500
    finally:
        # 4. Dọn dẹp (Xóa file tạm đã tải lên)
        if filepath and os.path.exists(filepath):
             os.remove(filepath)

if __name__ == '__main__':
    app.run(debug=False)