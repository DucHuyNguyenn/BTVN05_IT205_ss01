
# ====================================
# (1) THIẾT KẾ KIẾN TRÚC & LUỒNG DỮ LIỆU
# ====================================

# 5 trường thông tin cần thu thập:
# - patient_name
# - patient_id
# - body_temperature
# - heart_rate
# - body_weight

# Bảng thiết kế dữ liệu:
#
# patient_name      -> str
# patient_id        -> str
# body_temperature  -> float
# heart_rate        -> int
# body_weight       -> float

# Luồng chương trình:
# 1. Hiển thị màn hình chào
# 2. Thu thập dữ liệu bệnh nhân
# 3. Ép kiểu dữ liệu
# 4. In phiếu khám bệnh
# 5. In log hệ thống

# Prompt nhập liệu:
# - Có hướng dẫn rõ ràng
# - Có ví dụ cụ thể
# - Giúp người dùng nhập đúng định dạng

# ====================================
# (2) TRIỂN KHAI CODE
# ====================================
# ===== KHỐI KHỞI TẠO =====
print("====================================")
print(" HỆ THỐNG KIOSK KHÁM BỆNH TỰ ĐỘNG ")

# ===== KHỐI THU THẬP DỮ LIỆU =====
patient_name = input("Nhập họ tên bệnh nhân (VD: Nguyễn Văn A): ")
patient_id = input("Nhập mã bệnh nhân (VD: BN999): ")
temperature_input = input("Nhập nhiệt độ cơ thể dạng số thực (VD: 37.5): ")
heart_rate_input = input("Nhập nhịp tim dạng số nguyên (VD: 85): ")
weight_input = input("Nhập cân nặng dạng số thực kg (VD: 60.5): ")


# ===== KHỐI XỬ LÝ ÉP KIỂU =====

body_temperature = float(temperature_input)

heart_rate = int(heart_rate_input)

body_weight = float(weight_input)

# ===== KHỐI HIỂN THỊ =====
print("\n========== PHIẾU KHÁM BỆNH ==========")
print("Họ tên bệnh nhân :", patient_name)
print("Mã bệnh nhân     :", patient_id)
print("Nhiệt độ cơ thể  :", body_temperature, "độ C")
print("Nhịp tim         :", heart_rate, "nhịp/phút")
print("Cân nặng         :", body_weight, "kg")

# ===== LOG HỆ THỐNG =====

print("\n========== SYSTEM LOG ==========")

print("patient_name     :", type(patient_name))
print("patient_id       :", type(patient_id))
print("body_temperature :", type(body_temperature))
print("heart_rate       :", type(heart_rate))
print("body_weight      :", type(body_weight))



