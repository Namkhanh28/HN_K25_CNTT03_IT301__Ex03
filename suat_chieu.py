"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""

import re


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    time_text = text.strip()
    if not re.fullmatch(r"\d{2}:\d{2}", time_text):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    hour, minute = (int(part) for part in time_text.split(":"))
    if hour < 8 or hour > 23 or minute > 59:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return time_text


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    normalized_code = code.strip().upper()
    for show in shows:
        if show[0].upper() == normalized_code:
            return show
    raise ValueError(f"Không có suất {normalized_code}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    show_code = code.strip().upper()
    if not show_code:
        raise ValueError("Mã suất trống hoặc đã có: ")

    for show in shows:
        if show[0].upper() == show_code:
            raise ValueError(f"Mã suất trống hoặc đã có: {show_code}")

    film_name = film.strip()
    if not film_name:
        raise ValueError("Tên phim không được để trống")

    checked_time = check_time(time_text)
    try:
        seats = int(seats_text.strip())
    except (AttributeError, ValueError):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200") from None
    if seats < 0 or seats > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([show_code, film_name, checked_time, seats])
    return show_code


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    # Sao từng dòng để xếp không làm thay đổi lịch gốc.
    rows = [row[:] for row in shows]
    if mode not in ("gio", "ghe"):
        raise ValueError("Cách xếp không hợp lệ")

    pass_count = 0
    while True:
        pass_count += 1
        swapped = False
        for index in range(len(rows) - 1):
            current = rows[index]
            following = rows[index + 1]
            if mode == "gio":
                should_swap = (current[2], current[0].upper()) > (following[2], following[0].upper())
            else:
                should_swap = current[3] < following[3]
                if current[3] == following[3]:
                    should_swap = current[0].upper() > following[0].upper()

            if should_swap:
                rows[index], rows[index + 1] = following, current
                swapped = True

        # Chỉ dừng khi một lượt không đổi chỗ nào.
        if not swapped:
            break

    return rows, pass_count if rows else 0


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)
    try:
        quantity = int(qty_text.strip())
    except (AttributeError, ValueError):
        raise ValueError("Số vé phải từ 1 đến 10") from None
    if quantity < 1 or quantity > 10:
        raise ValueError("Số vé phải từ 1 đến 10")
    if quantity > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")

    show[3] -= quantity
    return show[3]
