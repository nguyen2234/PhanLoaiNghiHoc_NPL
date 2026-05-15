def tao_tu_vung(danh_sach_van_ban_da_tach_tu):
    tu_vung = set()
    for cac_tu in danh_sach_van_ban_da_tach_tu:
        for tu in cac_tu:
            tu_vung.add(tu)
    return sorted(list(tu_vung))

def vector_hoa(van_ban_da_tach_tu, tap_tu_vung):
    vector = [0] * len(tap_tu_vung)
    for tu in van_ban_da_tach_tu:
        if tu in tap_tu_vung:
            chi_so = tap_tu_vung.index(tu)
            vector[chi_so] += 1
    return vector

def trich_xuat_dac_trung_du_lieu(danh_sach_van_ban_da_tach_tu):
    tap_tu_vung = tao_tu_vung(danh_sach_van_ban_da_tach_tu)
    cac_vector_du_lieu = []
    for cac_tu in danh_sach_van_ban_da_tach_tu:
        vec = vector_hoa(cac_tu, tap_tu_vung)
        cac_vector_du_lieu.append(vec)
    return tap_tu_vung, cac_vector_du_lieu
