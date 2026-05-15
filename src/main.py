import json
import os
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from preprocessing import tien_xu_ly_van_ban, dem_tu, chuyen_chu_thuong, xoa_dau_cau_va_khoang_trang_thua, tach_tu, tim_tu_khoa, tai_tu_dung
from features import tao_tu_vung, vector_hoa, trich_xuat_dac_trung_du_lieu
from classifier import huan_luyen_naive_bayes, du_doan_naive_bayes

def in_duong_ke(tieu_de):
    print(f"\n{'='*50}\n{tieu_de}\n{'='*50}")

def main():
    thu_muc_goc = os.path.dirname(os.path.dirname(__file__))
    duong_dan_du_lieu = os.path.join(thu_muc_goc, 'data', 'dataset.json')
    duong_dan_tu_dung = os.path.join(thu_muc_goc, 'data', 'stopwords.txt')
    duong_dan_ket_qua = os.path.join(thu_muc_goc, 'results', 'output.txt')

    os.makedirs(os.path.dirname(duong_dan_ket_qua), exist_ok=True)

    in_duong_ke("PHẦN 1: KIẾN THỨC LẬP TRÌNH PYTHON CƠ BẢN")
    
    try:
        with open(duong_dan_du_lieu, 'r', encoding='utf-8') as f:
            du_lieu = json.load(f)
    except FileNotFoundError:
        print(f"Lỗi: Không tìm thấy file {duong_dan_du_lieu}")
        return

    cac_van_ban = [item['text'] for item in du_lieu]
    cac_nhan = [item['label'] for item in du_lieu]
    
    print(f"Số lượng văn bản trong danh sách: {len(cac_van_ban)}")

    print("\nSố từ trong từng văn bản (3 văn bản đầu):")
    for i in range(min(3, len(cac_van_ban))):
        print(f"Văn bản {i+1}: '{cac_van_ban[i]}' -> {dem_tu(cac_van_ban[i])} từ")

    van_ban_mau = cac_van_ban[0]
    print(f"\nVăn bản gốc: {van_ban_mau}")
    print(f"Chuẩn hóa chữ thường: {chuyen_chu_thuong(van_ban_mau)}")
    print(f"Xóa dấu câu & khoảng trắng: {xoa_dau_cau_va_khoang_trang_thua(chuyen_chu_thuong(van_ban_mau))}")

    tu_khoa_can_tim = ["sốt", "đám tang", "thi lại"]
    print(f"\nTìm từ khóa: {tu_khoa_can_tim}")
    ket_qua_tim_kiem = tim_tu_khoa(cac_van_ban, tu_khoa_can_tim)
    for kq in ket_qua_tim_kiem:
        print(f"  - VB {kq['chi_so']+1}: Tìm thấy {kq['tu_khoa_tim_thay']}")

    in_duong_ke("PHẦN 2: BÀI TOÁN ỨNG DỤNG XỬ LÝ NGÔN NGỮ TỰ NHIÊN")

    tu_dung = tai_tu_dung(duong_dan_tu_dung)
    
    print("Đang tiền xử lý tập dữ liệu mẫu...")
    du_lieu_da_tach_tu = []
    for van_ban in cac_van_ban:
        cac_tu = tien_xu_ly_van_ban(van_ban, tu_dung)
        du_lieu_da_tach_tu.append(cac_tu)

    print("Đang xây dựng tập từ vựng và trích xuất đặc trưng...")
    tap_tu_vung, cac_vector_du_lieu = trich_xuat_dac_trung_du_lieu(du_lieu_da_tach_tu)
    print(f"Kích thước tập từ vựng: {len(tap_tu_vung)} từ")

    print("Đang tính toán xác suất mô hình (Naive Bayes)...")
    cac_nhom, xac_suat_nhom, xac_suat_tu = huan_luyen_naive_bayes(cac_vector_du_lieu, cac_nhan, len(tap_tu_vung))
    
    print("\n--- Bắt đầu phân loại văn bản mới ---")
    van_ban_moi = "Em bị cảm lạnh và ho khan cả đêm, xin phép cô cho em nghỉ học buổi chiều nay để đi phòng khám."
    print(f"Văn bản mới: '{van_ban_moi}'")

    tu_moi = tien_xu_ly_van_ban(van_ban_moi, tu_dung)
    print(f"Sau khi tiền xử lý: {tu_moi}")

    vector_moi = vector_hoa(tu_moi, tap_tu_vung)

    diem_so, nhom_tot_nhat = du_doan_naive_bayes(vector_moi, cac_nhom, xac_suat_nhom, xac_suat_tu)

    print("\nĐiểm Log-Probability của từng nhóm:")
    for n in cac_nhom:
        print(f"  - Nhóm '{n}': {diem_so[n]:.4f}")

    nhan_xet = ""
    if nhom_tot_nhat == "sức khỏe":
        nhan_xet = "Lý do liên quan đến vấn đề sức khỏe cá nhân (ốm đau, khám bệnh)."
    elif nhom_tot_nhat == "gia đình":
        nhan_xet = "Lý do liên quan đến công việc gia đình hoặc người thân."
    elif nhom_tot_nhat == "cá nhân":
        nhan_xet = "Lý do cá nhân khác (xe cộ, giấy tờ...)."
    elif nhom_tot_nhat == "học tập":
        nhan_xet = "Lý do liên quan đến việc học tập khác (nghiên cứu khoa học, thi cử...)."

    print(f"\n=> KẾT QUẢ DỰ ĐOÁN: '{nhom_tot_nhat.upper()}'")
    print(f"=> NHẬN XÉT: {nhan_xet}")

    try:
        with open(duong_dan_ket_qua, 'w', encoding='utf-8') as f:
            f.write(f"Văn bản cần phân loại:\n{van_ban_moi}\n\n")
            f.write("Kết quả tiền xử lý:\n")
            f.write(f"Tokens: {tu_moi}\n\n")
            f.write("Điểm Log-Probability (càng lớn càng tốt):\n")
            for n in cac_nhom:
                f.write(f"  - Nhóm '{n}': {diem_so[n]:.4f}\n")
            f.write(f"\nNhãn dự đoán cuối cùng: {nhom_tot_nhat.upper()}\n")
            f.write(f"Nhận xét: {nhan_xet}\n")
        print(f"\n[Info] Kết quả đã được lưu vào file: {duong_dan_ket_qua}")
    except Exception as e:
        print(f"[Error] Không thể ghi file kết quả: {e}")

if __name__ == "__main__":
    main()
