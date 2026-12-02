"""Nghiệp vụ nhật ký quẹt thẻ ra vào tòa nhà văn phòng Viettel Tower.

Mỗi lượt quẹt là một list: [mã thẻ, giờ quẹt tính bằng phút từ 00:00]. Nhật ký xếp theo thời gian, cũ trước mới sau.
"""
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
    error_msg = "Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59"
    if not isinstance(text, str):
        raise ValueError(error_msg)

    cleaned = text.strip()
    # Kiểm tra đúng định dạng 5 ký tự HH:MM và hai phần đều là chữ số
    if len(cleaned) != 5 or cleaned[2] != ":":
        raise ValueError(error_msg)

    hour_part, minute_part = cleaned[:2], cleaned[3:]
    if not (hour_part.isdigit() and minute_part.isdigit()):
        raise ValueError(error_msg)

    hour = int(hour_part)
    minute = int(minute_part)
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError(error_msg)

    return hour * 60 + minute

def latest(logs, k):
    """List k lượt gần nhất, mới nhất trước (ít hơn k thì trả tất cả); không làm đổi logs."""
    if not isinstance(k, int) or isinstance(k, bool) or k <= 0:
        raise ValueError("Số lượt phải là số nguyên dương")

    total = len(logs)
    take = min(k, total)
    if take == 0:
        return []

    # Duyệt ngược từ cuối danh sách để lấy lượt mới nhất trước, sao chép từng phần tử để giữ logs nguyên vẹn
    return [logs[idx][:] for idx in range(total - 1, total - 1 - take, -1)]

def add_swipe(logs, card, time_text):
    """Ghi lượt quẹt vào cuối nhật ký, trả về lượt mới. Lỗi (nhật ký giữ nguyên):
    "Mã thẻ phải gồm VT và 4 chữ số", thông báo của parse_time,
    "Giờ quẹt không được sớm hơn lượt trước (<HH:MM>)"."""
    normalized_card = card.strip().upper() if isinstance(card, str) else ""
    if len(normalized_card) != 6 or not normalized_card.startswith("VT") or not normalized_card[2:].isdigit():
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

    swipe_minute = parse_time(time_text)

    if logs:
        last_minute = logs[-1][1]
        if swipe_minute < last_minute:
            raise ValueError(f"Giờ quẹt không được sớm hơn lượt trước ({to_text(last_minute)})")

    new_entry = [normalized_card, swipe_minute]
    logs.append(new_entry)
    return new_entry

def count_card(logs, card):
    """Số lượt quẹt của một thẻ (không phân biệt hoa thường)."""
    target_card = card.strip().upper() if isinstance(card, str) else ""
    total = 0
    for entry in logs:
        if entry[0].upper() == target_card:
            total += 1
    return total

def busiest_hour(logs):
    if not logs:
        return (None, 0)

    hour_counts = [0] * 24
    for _, minute in logs:
        hour = minute // 60
        if 0 <= hour <= 23:
            hour_counts[hour] += 1

    best_hour = 0
    for hour in range(1, 24):
        # Dùng dấu '>' nghiêm ngặt để khi số lượt bằng nhau luôn giữ giờ sớm hơn
        if hour_counts[hour] > hour_counts[best_hour]:
            best_hour = hour

    return (best_hour, hour_counts[best_hour])

def benchmark(sizes, number=10):
    """Đo bằng timeit trên make_big_logs(n) với từng n trong sizes. Trả về list bộ
    (n, ms một lần count_card(logs, "VT1000"), ms một lần busiest_hour(logs))."""
    results = []
    for n in sizes:
        logs = make_big_logs(n)
        count_ms = (timeit.timeit(lambda: count_card(logs, "VT1000"), number=number) / number) * 1000
        busiest_ms = (timeit.timeit(lambda: busiest_hour(logs), number=number) / number) * 1000
        results.append((n, count_ms, busiest_ms))
    return results