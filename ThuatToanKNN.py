import pandas as pd
import math
from collections import Counter
import os

# ==========================================
# 1. HÀM TÍNH KHOẢNG CÁCH EUCLIDEAN
# ==========================================
def euclidean_distance(point1, point2):
    distance = 0.0
    for i in range(len(point1)):
        distance += (point1[i] - point2[i]) ** 2
    return math.sqrt(distance)

# ==========================================
# 2. THUẬT TOÁN KNN
# ==========================================
def knn_predict(X_train, y_train, test_point, k):
    distances = []
    for i in range(len(X_train)):
        dist = euclidean_distance(test_point, X_train[i])
        distances.append((dist, y_train[i], X_train[i]))
    
    distances.sort(key=lambda x: x[0])
    k_nearest_neighbors = distances[:k]
    
    print(f"\n--- CHI TIẾT {k} LÁNG GIỀNG GẦN NHẤT ---")
    for dist, label, pt in k_nearest_neighbors:
        print(f"Điểm {pt} | Nhãn: '{label}' | Khoảng cách: {dist:.4f}")
        
    labels = [neighbor[1] for neighbor in k_nearest_neighbors]
    most_common_label = Counter(labels).most_common(1)[0][0]
    
    return most_common_label

# ==========================================
# 3. THỰC THI CHƯƠNG TRÌNH CHÍNH
# ==========================================
if __name__ == "__main__":
    print("=== CHƯƠNG TRÌNH KNN (1 FILE ĐẦU VÀO) ===")
    
    # 1. Nhập file huấn luyện
    input_path = "data.csv"
    
    if not os.path.exists(input_path):
        print(f"\n[LỖI] Không tìm thấy file '{input_path}'!")
        exit()

    try:
        df = pd.read_csv(input_path, encoding='utf-8-sig')

        # Lấy tên các cột đặc trưng (trừ cột cuối là nhãn)
        feature_names = df.columns[:-1]
        
        X_train = df.iloc[:, :-1].values  
        y_train = df.iloc[:, -1].values   
        
        K = int(input("2. Nhập số láng giềng K (VD: 3): "))
        
        # 2. Yêu cầu người dùng nhập giá trị cho điểm dữ liệu mới
        print("\n3. NHẬP THÔNG TIN CHO ĐIỂM DỮ LIỆU CẦN DỰ ĐOÁN:")
        new_point = []
        for feature in feature_names:
            val = float(input(f" - Vui lòng nhập giá trị cho '{feature}': "))
            new_point.append(val)
            
        # 3. Chạy thuật toán
        predicted_label = knn_predict(X_train, y_train, new_point, k=K)
        
        print("\n" + "=" * 50)
        print(f"KẾT QUẢ: Điểm dữ liệu mới có khả năng cao thuộc nhãn '{predicted_label}'")
        print("=" * 50)
        
        # 4. Tùy chọn xuất kết quả ra file
        save_opt = input("\nBạn có muốn lưu kết quả này ra file không? (y/n): ")
        if save_opt.strip().lower() == 'y':
            out_path = input("ketqua.txt")
            with open(out_path, 'w', encoding='utf-8-sig') as f:
                f.write(f"Dữ liệu huấn luyện sử dụng: {input_path}\n")
                f.write(f"Thông số điểm mới nhập: {dict(zip(feature_names, new_point))}\n")
                f.write(f"Số láng giềng K = {K}\n")
                f.write(f"-> KẾT QUẢ DỰ ĐOÁN NHÃN: {predicted_label}\n")
            print(f"Đã lưu báo cáo thành công tại: {out_path}")
            
    except Exception as e:
        print(f"\n[LỖI] Xảy ra lỗi: {e}")