"""Chương trình menu dòng lệnh nhật ký quẹt thẻ Viettel Tower. Chạy: python main.py"""
from quet_the import make_logs, to_text, latest, add_swipe, count_card, busiest_hour, benchmark
SIZES = (20000, 40000, 80000)

def show_menu():
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")

def latest_menu(logs):
    raw_k = input("Số lượt cần xem: ").strip()
    try:
        k = int(raw_k)
        if k <= 0:
            raise ValueError("Số lượt phải là số nguyên dương")
        recent_logs = latest(logs, k)
    except ValueError:
        print("Lỗi: Số lượt phải là số nguyên dương")
        return

    for index, (card, minute) in enumerate(recent_logs, start=1):
        print(f"{index}. {to_text(minute)} | {card}")

def add_menu(logs):
    card = input("Mã thẻ: ")
    time_text = input("Giờ quẹt (HH:MM): ")
    try:
        new_entry = add_swipe(logs, card, time_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    print(f"Đã ghi lượt {new_entry[0]} lúc {to_text(new_entry[1])}. Tổng {len(logs)} lượt.")

def search_menu(logs):
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")
    sub_choice = input("Chọn tra cứu: ").strip()

    if sub_choice == "1":
        card = input("Mã thẻ: ")
        total = count_card(logs, card)
        normalized_card = card.strip().upper()
        print(f"Thẻ {normalized_card} quẹt {total} lượt.")
    elif sub_choice == "2":
        hour, total = busiest_hour(logs)
        if hour is None:
            print("Nhật ký rỗng, chưa có giờ đông nhất.")
        else:
            print(f"Giờ đông nhất: {hour:02d}:00-{hour:02d}:59 với {total} lượt.")
    else:
        print("Lựa chọn không hợp lệ.")

def benchmark_menu():
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")
    rows = benchmark(SIZES, number=10)

    prev_count_ms = None
    prev_busiest_ms = None

    for n, count_ms, busiest_ms in rows:
        if prev_count_ms is None or prev_count_ms <= 0:
            count_cell = f"{count_ms:.2f}"
        else:
            ratio_count = count_ms / prev_count_ms
            count_cell = f"{count_ms:.2f} (x{ratio_count:.1f})"

        if prev_busiest_ms is None or prev_busiest_ms <= 0:
            busiest_cell = f"{busiest_ms:.2f}"
        else:
            ratio_busiest = busiest_ms / prev_busiest_ms
            busiest_cell = f"{busiest_ms:.2f} (x{ratio_busiest:.1f})"

        print(f"{n} | {count_cell} | {busiest_cell}")
        prev_count_ms = count_ms
        prev_busiest_ms = busiest_ms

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