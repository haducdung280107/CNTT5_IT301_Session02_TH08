from voucher import (
    benchmark,
    find_duplicates_v1,
    find_duplicates_v2,
    issue,
    lay_k_voucher_gan_nhat,
    make_vouchers,
    tinh_tong_gia_tri,
)
def dinh_dang_danh_sach_trung(ds_trung):
    if len(ds_trung) == 0:
        return "Không có mã trùng."
    phan_tu_chuoi = []
    for ma, so_lan in ds_trung:
        phan_tu_chuoi.append(f"{ma} ({so_lan} lần)")
    return "Mã trùng: " + ", ".join(phan_tu_chuoi)
def xu_ly_chuc_nang_1(vouchers):
    print("1. Toàn bộ  2. k voucher gần nhất")
    chon = input("Chọn cách xem: ").strip()
    if chon != "1" and chon != "2":
        print("Lựa chọn không hợp lệ.")
        return
    if len(vouchers) == 0:
        print("Lô voucher đang trống.")
        return
    if chon == "1":
        for i in range(len(vouchers)):
            ma, gia_tri = vouchers[i]
            print(f"{i + 1}. {ma} | {gia_tri}k")
        tong_gt = tinh_tong_gia_tri(vouchers)
        print(f"Tổng: {len(vouchers)} voucher, giá trị {tong_gt}k")
    else:
        nhap_k = input("Số voucher: ").strip()
        if not nhap_k.isdigit() or int(nhap_k) <= 0:
            print("Lỗi: Số voucher phải là số nguyên dương")
            return
        k = int(nhap_k)
        ds_gan_nhat = lay_k_voucher_gan_nhat(vouchers, k)
        for i in range(len(ds_gan_nhat)):
            ma, gia_tri = ds_gan_nhat[i]
            print(f"{i + 1}. {ma} | {gia_tri}k")
def xu_ly_chuc_nang_2(vouchers):
    ma = input("Mã voucher: ")
    nhap_gia = input("Giá trị (nghìn đồng): ").strip()
    if nhap_gia.isdigit():
        gia_tri = int(nhap_gia)
    elif nhap_gia.startswith("-") and nhap_gia[1:].isdigit():
        gia_tri = int(nhap_gia)
    else:
        gia_tri = nhap_gia
    _, thong_bao = issue(vouchers, ma, gia_tri)
    print(thong_bao)
def xu_ly_chuc_nang_3(vouchers):
    print("1. Giải pháp 1  2. Giải pháp 2")
    chon = input("Chọn giải pháp: ").strip()
    if chon == "1":
        ds_trung = find_duplicates_v1(vouchers)
        print(dinh_dang_danh_sach_trung(ds_trung))
    elif chon == "2":
        ds_trung = find_duplicates_v2(vouchers)
        print(dinh_dang_danh_sach_trung(ds_trung))
    else:
        print("Lựa chọn không hợp lệ.")
def xu_ly_chuc_nang_4():
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    cac_dong = benchmark()
    for n, ms_v1, ti_le_v1, ms_v2, ti_le_v2 in cac_dong:
        if ti_le_v1 is None:
            cot_1 = f"{ms_v1:.1f}"
        else:
            cot_1 = f"{ms_v1:.1f} (x{ti_le_v1:.1f})"
        if ti_le_v2 is None:
            cot_2 = f"{ms_v2:.1f}"
        else:
            cot_2 = f"{ms_v2:.1f} (x{ti_le_v2:.1f})"
        print(f"{n} | {cot_1} | {cot_2}")
def main():
    vouchers = make_vouchers()
    while True:
        print("\n===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
        print("1. Xem lô voucher")
        print("2. Phát thêm voucher")
        print("3. Kiểm tra mã trùng")
        print("4. Đo so sánh hai giải pháp")
        print("5. Thoát")
        lua_chon = input("Chọn chức năng (1-5): ").strip()
        if lua_chon == "1":
            xu_ly_chuc_nang_1(vouchers)
        elif lua_chon == "2":
            xu_ly_chuc_nang_2(vouchers)
        elif lua_chon == "3":
            xu_ly_chuc_nang_3(vouchers)
        elif lua_chon == "4":
            xu_ly_chuc_nang_4()
        elif lua_chon == "5":
            print("Đã khóa lô voucher. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
if __name__ == "__main__":
    main()