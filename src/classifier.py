import math

def huan_luyen_naive_bayes(cac_vector_du_lieu, cac_nhan, kich_thuoc_tu_vung):
    cac_nhom = list(set(cac_nhan))
    so_luong_nhom = {n: 0 for n in cac_nhom}
    
    so_luong_tu_trong_nhom = {n: [0] * kich_thuoc_tu_vung for n in cac_nhom}
    tong_tu_trong_nhom = {n: 0 for n in cac_nhom}
    
    so_tai_lieu = len(cac_nhan)
    
    for i in range(so_tai_lieu):
        nhan = cac_nhan[i]
        vector = cac_vector_du_lieu[i]
        
        so_luong_nhom[nhan] += 1
        
        for chi_so_tu in range(kich_thuoc_tu_vung):
            so_luong = vector[chi_so_tu]
            so_luong_tu_trong_nhom[nhan][chi_so_tu] += so_luong
            tong_tu_trong_nhom[nhan] += so_luong
            
    xac_suat_nhom = {}
    xac_suat_tu = {n: [0.0] * kich_thuoc_tu_vung for n in cac_nhom}
    
    for n in cac_nhom:
        xac_suat_nhom[n] = so_luong_nhom[n] / so_tai_lieu
        
        for chi_so_tu in range(kich_thuoc_tu_vung):
            xac_suat = (so_luong_tu_trong_nhom[n][chi_so_tu] + 1) / (tong_tu_trong_nhom[n] + kich_thuoc_tu_vung)
            xac_suat_tu[n][chi_so_tu] = xac_suat
            
    return cac_nhom, xac_suat_nhom, xac_suat_tu

def du_doan_naive_bayes(vector, cac_nhom, xac_suat_nhom, xac_suat_tu):
    diem_so = {}
    
    for n in cac_nhom:
        diem = math.log(xac_suat_nhom[n])
        
        for chi_so_tu in range(len(vector)):
            so_luong = vector[chi_so_tu]
            if so_luong > 0:
                diem += so_luong * math.log(xac_suat_tu[n][chi_so_tu])
                
        diem_so[n] = diem
        
    nhom_tot_nhat = max(diem_so, key=diem_so.get)
    
    return diem_so, nhom_tot_nhat
