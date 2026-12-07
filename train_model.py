import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
import os

# --- 1. Cấu hình Tham số ---
DATA_DIR = 'data/train'
MODEL_SAVE_PATH = 'model/deepfake_detector_model.h5' # Đảm bảo thư mục 'model' tồn tại
IMG_SIZE = (128, 128)
BATCH_SIZE = 32
EPOCHS = 5 

# --- 2. Chuẩn bị Dữ liệu với ImageDataGenerator ---
# Tăng cường dữ liệu (Data Augmentation) để mô hình học tốt hơn
train_datagen = ImageDataGenerator(
    rescale=1./255,          # Chuẩn hóa (Normalization)
    rotation_range=20,       # Xoay ảnh ngẫu nhiên
    width_shift_range=0.2,   # Dịch chuyển ngang ngẫu nhiên
    height_shift_range=0.2,  # Dịch chuyển dọc ngẫu nhiên
    shear_range=0.2,         # Biến dạng cắt ngẫu nhiên
    zoom_range=0.2,          # Phóng to/thu nhỏ ngẫu nhiên
    horizontal_flip=True,    # Lật ngang ngẫu nhiên
    fill_mode='nearest'
)

# Load dữ liệu từ thư mục
train_generator = train_datagen.flow_from_directory(
    DATA_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='binary' # Phân loại 2 lớp: FAKE và REAL
)

# --- 3. Xây dựng Mô hình CNN Đơn giản ---
model = Sequential([
    Conv2D(32, (3, 3), activation='relu', input_shape=(IMG_SIZE[0], IMG_SIZE[1], 3)),
    MaxPooling2D((2, 2)),
    Conv2D(64, (3, 3), activation='relu'),
    MaxPooling2D((2, 2)),
    Conv2D(128, (3, 3), activation='relu'),
    MaxPooling2D((2, 2)),
    Flatten(),
    Dropout(0.6), # Ngăn ngừa overfitting
    Dense(512, activation='relu'),
    Dense(1, activation='sigmoid') # Lớp đầu ra cho phân loại nhị phân
])

# --- 4. Biên dịch và Huấn luyện Mô hình ---
model.compile(optimizer='adam',
              loss='binary_crossentropy',
              metrics=['accuracy'])

print("Bắt đầu Huấn luyện Mô hình...")

# Huấn luyện
history = model.fit(
    train_generator,
    steps_per_epoch=train_generator.samples // BATCH_SIZE,
    epochs=EPOCHS
)

# --- 5. Lưu Mô hình ---
os.makedirs(os.path.dirname(MODEL_SAVE_PATH), exist_ok=True)
model.save(MODEL_SAVE_PATH)
print(f"\n Huấn luyện hoàn tất! Mô hình đã được lưu tại: {MODEL_SAVE_PATH}")