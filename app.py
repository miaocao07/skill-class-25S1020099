HOC_PHI = 100000
lop = [
 {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
 {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
 {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]

def dang_ky(ma_lop, ma_sv):
    for l in lop:
        if l["ma"] == ma_lop:

            if len(l["ds_sv"]) >= l["si_so"]:
                return False

            if ma_sv in l["ds_sv"]:
                return False

            l["ds_sv"].append(ma_sv)

            return True

    return False


def xem_lop():
    tong_hoc_phi = 0

    for l in lop:
        so_sv = len(l["ds_sv"])

        print("Mã lớp:", l["ma"])
        print("Tên lớp:", l["ten"])
        print("Số sinh viên đã đăng ký:", so_sv)
        print("Sĩ số:", l["si_so"])
        print("-------------------------")

        tong_hoc_phi += so_sv * HOC_PHI

    return tong_hoc_phi


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    l_cu = None
    l_moi = None

    # Tìm lớp cũ và lớp mới
    for l in lop:
        if l["ma"] == lop_cu:
            l_cu = l

        if l["ma"] == lop_moi:
            l_moi = l

    # Kiểm tra hai lớp có tồn tại không
    if l_cu is None or l_moi is None:
        return False

    # Kiểm tra sinh viên có trong lớp cũ không
    if ma_sv not in l_cu["ds_sv"]:
        return False

    # Kiểm tra sinh viên đã có trong lớp mới chưa
    if ma_sv in l_moi["ds_sv"]:
        return False

    # Kiểm tra lớp mới đã đủ sĩ số chưa
    if len(l_moi["ds_sv"]) >= l_moi["si_so"]:
        return False

    # Chuyển sinh viên
    l_cu["ds_sv"].remove(ma_sv)
    l_moi["ds_sv"].append(ma_sv)

    return True

if __name__ == "__main__":
 print("Đăng ký lớp kỹ năng")