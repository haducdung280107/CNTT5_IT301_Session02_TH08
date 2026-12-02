import timeit
def make_vouchers():
    return [
        ["LZ8K2Q1A", 50],
        ["LZ3M9P0B", 20],
        ["LZ8K2Q1A", 50],
        ["LZ7T4R2C", 100],
        ["LZ3M9P0B", 20],
        ["LZ1X5W6D", 10],
        ["LZ8K2Q1A", 50],
    ]
def make_big_vouchers(n):
    gia_tri_mau = [10, 20, 50, 100]
    ds = []
    for i in range(n):
        so_ma = i % 75000
        ma = f"LZ{so_ma:06d}"
        gia_tri = gia_tri_mau[i % 4]
        ds.append([ma, gia_tri])
    return ds
def chuan_hoa_ma_voucher(ma):
    if not isinstance(ma, str):
        return ""
    return ma.strip().upper()
def kiem_tra_ma_voucher(ma):
    ma_chuan = chuan_hoa_ma_voucher(ma)
    if len(ma_chuan) != 8:
        return False
    if ma_chuan[:2] != "LZ":
        return False
    for ky_tu in ma_chuan:
        la_chu_hoa = "A" <= ky_tu <= "Z"
        la_chu_so = "0" <= ky_tu <= "9"
        if not (la_chu_hoa or la_chu_so):
            return False
    return True
def tinh_tong_gia_tri(vouchers):
    tong = 0
    for item in vouchers:
        tong += item[1]
    return tong
def lay_k_voucher_gan_nhat(vouchers, k):
    if k <= 0 or len(vouchers) == 0:
        return []
    bat_dau = len(vouchers) - 1
    ket_thuc = max(-1, len(vouchers) - k - 1)
    ket_qua = []
    for i in range(bat_dau, ket_thuc, -1):
        ket_qua.append(vouchers[i])
    return ket_qua
def issue(vouchers, ma, gia_tri):
    if not kiem_tra_ma_voucher(ma):
        return False, "Lỗi: Mã voucher phải bắt đầu bằng LZ và gồm 8 ký tự chữ hoặc số."
    gia_tri_hop_le = (10, 20, 50, 100)
    if isinstance(gia_tri, bool) or not isinstance(gia_tri, int) or gia_tri not in gia_tri_hop_le:
        return False, "Lỗi: Giá trị voucher phải là một trong các mức 10, 20, 50, 100."
    ma_chuan = chuan_hoa_ma_voucher(ma)
    vouchers.append([ma_chuan, gia_tri])
    return True, f"Đã phát {ma_chuan} trị giá {gia_tri}k. Lô có {len(vouchers)} voucher."
def find_duplicates_v1(vouchers):
    if len(vouchers) < 2:
        return []
    ds_ma = []
    for item in vouchers:
        ds_ma.append(item[0])
    ds_ma.sort()
    ket_qua = []
    i = 0
    n = len(ds_ma)
    while i < n:
        j = i + 1
        while j < n and ds_ma[j] == ds_ma[i]:
            j += 1
        so_lan = j - i
        if so_lan >= 2:
            ket_qua.append([ds_ma[i], so_lan])
        i = j
    return ket_qua
def find_duplicates_v2(vouchers):
    if len(vouchers) < 2:
        return []
    ds_ma = [item[0] for item in vouchers]
    ds_ma.sort()
    ket_qua = []
    ma_hien_tai = ds_ma[0]
    dem = 1
    for i in range(1, len(ds_ma)):
        if ds_ma[i] == ma_hien_tai:
            dem += 1
        else:
            if dem >= 2:
                ket_qua.append([ma_hien_tai, dem])
            ma_hien_tai = ds_ma[i]
            dem = 1
    if dem >= 2:
        ket_qua.append([ma_hien_tai, dem])
    return ket_qua
def benchmark():
    cac_moc = [1000, 2000, 4000]
    ket_qua = []
    ms_v1_truoc = None
    ms_v2_truoc = None
    for n in cac_moc:
        lo_gia_lap = make_big_vouchers(n)
        t_v1_sec = timeit.timeit(stmt=lambda: find_duplicates_v1(lo_gia_lap),number=1,)
        t_v2_sec = timeit.timeit(stmt=lambda: find_duplicates_v2(lo_gia_lap),number=1,)
        ms_v1 = t_v1_sec * 1000.0
        ms_v2 = t_v2_sec * 1000.0
        ti_le_v1 = None if ms_v1_truoc is None or ms_v1_truoc == 0 else ms_v1 / ms_v1_truoc
        ti_le_v2 = None if ms_v2_truoc is None or ms_v2_truoc == 0 else ms_v2 / ms_v2_truoc
        ket_qua.append((n, ms_v1, ti_le_v1, ms_v2, ti_le_v2))
        ms_v1_truoc = ms_v1
        ms_v2_truoc = ms_v2
    return ket_qua