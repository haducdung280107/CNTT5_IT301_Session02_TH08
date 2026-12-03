from quet_the import make_logs, to_text, latest, add_swipe, count_card, busiest_hour, benchmark
SIZES = (20000, 40000, 80000)
def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")
def latest_menu(logs):
    """Chức năng 1: hỏi số lượt k (số nguyên dương), in k lượt gần nhất "<i>. <HH:MM> | <mã thẻ>"."""
    raw_k = input("Số lượt cần xem: ").strip()
    if not (raw_k.isdigit() and raw_k.isascii()) or int(raw_k) <= 0:
        print("Lỗi: Số lượt phải là số nguyên dương")
        return
    k = int(raw_k)
    for index, (card, minute) in enumerate(latest(logs, k), start=1):
        print(f"{index}. {to_text(minute)} | {card}")
def add_menu(logs):
    """Chức năng 2: hỏi mã thẻ, giờ quẹt; in kết quả hoặc "Lỗi: <thông báo>"."""
    card = input("Mã thẻ: ")
    time_text = input("Giờ quẹt (HH:MM): ")
    try:
        entry = add_swipe(logs, card, time_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã ghi lượt {entry[0]} lúc {to_text(entry[1])}. Tổng {len(logs)} lượt.")
def search_menu(logs):
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")
    sub_choice = input("Chọn tra cứu: ").strip()
    if sub_choice == "1":
        card = input("Mã thẻ: ").strip().upper()
        print(f"Thẻ {card} quẹt {count_card(logs, card)} lượt.")
    elif sub_choice == "2":
        hour, count = busiest_hour(logs)
        if hour is None:
            print("Nhật ký hiện đang trống.")
        else:
            print(f"Giờ đông nhất: {hour:02d}:00-{hour:02d}:59 với {count} lượt.")
    else:
        print("Lựa chọn không hợp lệ.")
def benchmark_menu():
    rows = benchmark(SIZES)
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")
    prev_count = None
    prev_busiest = None
    for n, count_ms, busiest_ms in rows:
        if prev_count is None:
            print(f"{n} | {count_ms:.2f} | {busiest_ms:.2f}")
        else:
            count_ratio = count_ms / max(prev_count, 1e-9)
            busiest_ratio = busiest_ms / max(prev_busiest, 1e-9)
            print(f"{n} | {count_ms:.2f} (x{count_ratio:.1f}) | {busiest_ms:.2f} (x{busiest_ratio:.1f})")
        prev_count = count_ms
        prev_busiest = busiest_ms
def main():
    logs = make_logs()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            latest_menu(logs)
        elif choice == "2":
            add_menu(logs)
        elif choice == "3":
            search_menu(logs)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
if __name__ == "__main__":
    main()
