# 1. Khởi tạo dữ liệu
data = [
    ["Sữa", "Bánh mì"],
    ["Sữa", "Tả"],
    ["Sữa", "Bánh mì", "Bơ"],
    ["Bánh mì", "Bơ"],
    ["Sữa", "Bánh mì"]
]

N = len(data)

# Hàm hỗ trợ đếm số lần xuất hiện của một tập hợp vật phẩm
def count_occurrence(itemset):
    count = 0
    for transaction in data:
        if all(item in transaction for item in itemset):
            count += 1
    return count

# 2. Định nghĩa hàm tính các chỉ số
def calculate_metrics(X, Y):
    # X và Y là các list, ví dụ X=["Bánh mì"], Y=["Bơ"]
    count_X = count_occurrence(X)
    count_Y = count_occurrence(Y)
    count_XY = count_occurrence(X + Y)
    
    support = count_XY / N
    confidence = count_XY / count_X if count_X > 0 else 0
    
    # Lift = Support(X U Y) / (Support(X) * Support(Y))
    support_X = count_X / N
    support_Y = count_Y / N
    lift = support / (support_X * support_Y) if (support_X * support_Y) > 0 else 0
    
    return round(support, 2), round(confidence, 2), round(lift, 2)

# --- Thực hiện các bài tập ---

print(f"{'Luật':<25} | {'Support':<8} | {'Conf':<8} | {'Lift':<8}")
print("-" * 55)

# Bài tập 2: {Bánh mì} -> {Bơ}
s2, c2, l2 = calculate_metrics(["Bánh mì"], ["Bơ"])
print(f"{'{Bánh mì} -> {Bơ}':<25} | {s2:<8} | {c2:<8} | {l2:<8}")

# Bài tập 3: {Bơ} -> {Bánh mì}
s3, c3, l3 = calculate_metrics(["Bơ"], ["Bánh mì"])
print(f"{'{Bơ} -> {Bánh mì}':<25} | {s3:<8} | {c3:<8} | {l3:<8}")

# Bài tập 4: Một số luật khác
other_rules = [
    (["Sữa"], ["Bánh mì"]),
    (["Sữa"], ["Tả"]),
    (["Bánh mì"], ["Sữa"])
]

for X, Y in other_rules:
    s, c, l = calculate_metrics(X, Y)
    rule_str = f"{{{', '.join(X)}}} -> {{{', '.join(Y)}}}"
    print(f"{rule_str:<25} | {s:<8} | {c:<8} | {l:<8}")