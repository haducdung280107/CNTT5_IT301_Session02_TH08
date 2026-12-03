import timeit

SAMPLE_LOGS = [
    ["VT1024", 470], ["VT2048", 475], ["VT1024", 485], ["VT3001", 490],
    ["VT2048", 520], ["VT1024", 720], ["VT3001", 725], ["VT4096", 810],
]


def make_logs():
    """Có sẵn. Trả về bản sao nhật ký mẫu."""
    return [log[:] for log in SAMPLE_LOGS]


def make_big_logs(n):
    """Có sẵn. Nhật ký giả lập n lượt (xếp theo thời gian) dùng để đo hiệu năng."""
    return [[f"VT{1000 + k % 500}", k * 1440 // n] for k in range(n)]


def to_text(minute):
    """Có sẵn. 485 -> "08:05"."""
    return f"{minute // 60:02d}:{minute % 60:02d}"


def parse_time(text):
    """Đổi "HH:MM" thành số phút từ 00:00. Sai dạng hoặc ngoài 00:00-23:59 báo
    ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")."""
    if not isinstance(text, str):
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")
    cleaned = text.strip()
    if (
        len(cleaned) != 5
        or cleaned[2] != ":"
        or not (cleaned[:2].isdigit() and cleaned[:2].isascii())
        or not (cleaned[3:].isdigit() and cleaned[3:].isascii())
    ):
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")

    hours = int(cleaned[:2])
    minutes = int(cleaned[3:])
    if hours > 23 or minutes > 59:
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")
    return hours * 60 + minutes


def latest(logs, k):
    """List k lượt gần nhất, mới nhất trước (ít hơn k thì trả tất cả); không làm đổi logs."""
    if k <= 0 or not logs:
        return []
    return list(reversed(logs[-k:]))


def add_swipe(logs, card, time_text):
    """Ghi lượt quẹt vào cuối nhật ký, trả về lượt mới. Lỗi (nhật ký giữ nguyên):
    "Mã thẻ phải gồm VT và 4 chữ số", thông báo của parse_time,
    "Giờ quẹt không được sớm hơn lượt trước (<HH:MM>)"."""
    if not isinstance(card, str):
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")
    clean_card = card.strip().upper()
    if len(clean_card) != 6 or not clean_card.startswith("VT") or not (clean_card[2:].isdigit() and clean_card[2:].isascii()):
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

    minute = parse_time(time_text)
    if logs and minute < logs[-1][1]:
        raise ValueError(f"Giờ quẹt không được sớm hơn lượt trước ({to_text(logs[-1][1])})")

    new_entry = [clean_card, minute]
    logs.append(new_entry)
    return new_entry


def count_card(logs, card):
    """Số lượt quẹt của một thẻ (không phân biệt hoa thường)."""
    target = card.strip().upper()
    count = 0
    for log in logs:
        if log[0].upper() == target:
            count += 1
    return count


def busiest_hour(logs):
    """(giờ đông nhất 0-23, số lượt trong giờ đó); bằng nhau lấy giờ sớm hơn; nhật ký rỗng trả (None, 0).
    Dùng một list 24 bộ đếm: bộ nhớ phụ không tăng theo số lượt."""
    if not logs:
        return None, 0

    # Chỉ dùng đúng 24 ô đếm cố định cho 24 giờ -> bộ nhớ phụ O(1).
    hour_counts = [0] * 24
    for _, minute in logs:
        hour_counts[minute // 60] += 1

    best_hour = 0
    for hour in range(1, 24):
        if hour_counts[hour] > hour_counts[best_hour]:
            best_hour = hour
    return best_hour, hour_counts[best_hour]


def benchmark(sizes, number=10):
    """Đo bằng timeit trên make_big_logs(n) với từng n trong sizes. Trả về list bộ
    (n, ms một lần count_card(logs, "VT1000"), ms một lần busiest_hour(logs))."""
    rows = []
    for n in sizes:
        logs = make_big_logs(n)
        count_ms = (timeit.timeit(lambda: count_card(logs, "VT1000"), number=number) / number) * 1000
        busiest_ms = (timeit.timeit(lambda: busiest_hour(logs), number=number) / number) * 1000
        rows.append((n, count_ms, busiest_ms))
    return rows
