import os
import json
import sys
import io
from flask import Flask, request, render_template

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Nạp các hàm từ hệ thống cũ
from preprocessing import tien_xu_ly_van_ban, tai_tu_dung
from features import trich_xuat_dac_trung_du_lieu, vector_hoa
from classifier import huan_luyen_naive_bayes, du_doan_naive_bayes

app = Flask(__name__, template_folder='../templates', static_folder='../static')

# Biến toàn cục lưu trữ mô hình
tap_tu_vung = []
cac_nhom = []
xac_suat_nhom = {}
xac_suat_tu = {}
tu_dung = set()

def khoi_tao_mo_hinh():
    """Hàm này chạy 1 lần khi server khởi động để nạp dữ liệu và train mô hình"""
    global tap_tu_vung, cac_nhom, xac_suat_nhom, xac_suat_tu, tu_dung
    
    thu_muc_goc = os.path.dirname(os.path.dirname(__file__))
    duong_dan_du_lieu = os.path.join(thu_muc_goc, 'data', 'dataset.json')
    duong_dan_tu_dung = os.path.join(thu_muc_goc, 'data', 'stopwords.txt')
    
    # 1. Nạp từ dừng
    tu_dung = tai_tu_dung(duong_dan_tu_dung)
    
    # 2. Nạp dataset
    with open(duong_dan_du_lieu, 'r', encoding='utf-8') as f:
        du_lieu = json.load(f)
        
    cac_van_ban = [item['text'] for item in du_lieu]
    cac_nhan = [item['label'] for item in du_lieu]
    
    # 3. Tiền xử lý tập mẫu
    du_lieu_da_tach_tu = [tien_xu_ly_van_ban(vb, tu_dung) for vb in cac_van_ban]
    
    # 4. Trích xuất đặc trưng
    tap_tu_vung, cac_vector_du_lieu = trich_xuat_dac_trung_du_lieu(du_lieu_da_tach_tu)
    
    # 5. Huấn luyện Naive Bayes
    cac_nhom, xac_suat_nhom, xac_suat_tu = huan_luyen_naive_bayes(
        cac_vector_du_lieu, cac_nhan, len(tap_tu_vung)
    )
    print(f"[*] Đã huấn luyện xong mô hình. Từ vựng: {len(tap_tu_vung)} từ. Số nhóm: {len(cac_nhom)}")

# Chạy khởi tạo ngay khi nạp file
khoi_tao_mo_hinh()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        van_ban_moi = request.form.get('text_input', '')
        
        if van_ban_moi.strip():
            # Bước 1: Tiền xử lý
            tu_moi = tien_xu_ly_van_ban(van_ban_moi, tu_dung)
            # Bước 2: Vector hóa
            vector_moi = vector_hoa(tu_moi, tap_tu_vung)
            # Bước 3: Dự đoán
            diem_so, nhom_tot_nhat = du_doan_naive_bayes(vector_moi, cac_nhom, xac_suat_nhom, xac_suat_tu)
            
            # Tạo lời nhận xét
            nhan_xet = ""
            if nhom_tot_nhat == "sức khỏe":
                nhan_xet = "Lý do liên quan đến vấn đề sức khỏe cá nhân (ốm đau, khám bệnh)."
            elif nhom_tot_nhat == "gia đình":
                nhan_xet = "Lý do liên quan đến công việc gia đình hoặc người thân."
            elif nhom_tot_nhat == "cá nhân":
                nhan_xet = "Lý do cá nhân khác (xe cộ, giấy tờ, tai nạn...)."
            elif nhom_tot_nhat == "học tập":
                nhan_xet = "Lý do liên quan đến việc học tập khác (nghiên cứu, thi cử, deadline...)."

            result = {
                'label': nhom_tot_nhat,
                'comment': nhan_xet,
                'scores': diem_so
            }
            
            return render_template('index.html', user_input=van_ban_moi, result=result)
            
    return render_template('index.html')

if __name__ == '__main__':
    # Chạy server ở chế độ debug
    app.run(debug=True, host='0.0.0.0', port=5000)
