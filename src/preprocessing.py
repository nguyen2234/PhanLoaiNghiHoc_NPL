import string
import os
import json

def chuyen_chu_thuong(van_ban):
    return van_ban.lower()

def xoa_dau_cau_va_khoang_trang_thua(van_ban):
    for dau_cau in string.punctuation:
        van_ban = van_ban.replace(dau_cau, ' ')
    cac_tu = van_ban.split()
    return ' '.join(cac_tu)

def tach_tu(van_ban):
    return van_ban.split()

def dem_tu(van_ban):
    cac_tu = tach_tu(van_ban)
    return len(cac_tu)

def tim_tu_khoa(cac_van_ban, cac_tu_khoa):
    ket_qua = []
    for i, van_ban in enumerate(cac_van_ban):
        van_ban_thuong = chuyen_chu_thuong(van_ban)
        tim_thay = [tk for tk in cac_tu_khoa if chuyen_chu_thuong(tk) in van_ban_thuong]
        if tim_thay:
            ket_qua.append({"chi_so": i, "van_ban": van_ban, "tu_khoa_tim_thay": tim_thay})
    return ket_qua

def tai_tu_dung(duong_dan_file):
    try:
        with open(duong_dan_file, 'r', encoding='utf-8') as f:
            return set(f.read().splitlines())
    except FileNotFoundError:
        return set()

def tai_tu_viet_tat(duong_dan_file=None):
    if duong_dan_file is None:
        thu_muc_goc = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        duong_dan_file = os.path.join(thu_muc_goc, 'data', 'abbreviations.json')
    try:
        with open(duong_dan_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return {}

DANH_SACH_VIET_TAT = tai_tu_viet_tat()

def tien_xu_ly_van_ban(van_ban, tu_dung=None, tu_viet_tat=None):
    if tu_viet_tat is None:
        tu_viet_tat = DANH_SACH_VIET_TAT
    van_ban = chuyen_chu_thuong(van_ban)
    van_ban = xoa_dau_cau_va_khoang_trang_thua(van_ban)
    cac_tu = tach_tu(van_ban)
    cac_tu = [tu_viet_tat.get(tu, tu) for tu in cac_tu]
    if tu_dung:
        cac_tu = [tu for tu in cac_tu if tu not in tu_dung]
    return cac_tu


