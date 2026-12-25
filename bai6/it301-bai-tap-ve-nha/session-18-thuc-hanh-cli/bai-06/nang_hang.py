"""Danh sách chờ nâng hạng ghế của Vietnam Airlines: xếp ưu tiên theo nhiều tiêu chí bằng một khóa tuple."""

TIERS = ("Bạch kim", "Vàng", "Titan", "Bạc", "Thường")  # thứ tự ưu tiên giảm dần
TIER_RANK = {name: k for k, name in enumerate(TIERS)}    # Bạch kim -> 0, ..., Thường -> 4


def make_waitlist():
    """Có sẵn. Dữ liệu mẫu: list (mã, tên, hạng thẻ, điểm tích lũy, giờ check-in) theo thứ tự đăng ký chờ."""
    return [("VN1001", "An", "Bạc", 52000, "06:40"), ("VN1002", "Bình", "Vàng", 88000, "06:55"),
            ("VN1003", "Chi", "Bạch kim", 150000, "07:20"), ("VN1004", "Dũng", "Vàng", 88000, "06:30"),
            ("VN1005", "Giang", "Titan", 61000, "06:10"), ("VN1006", "Hà", "Thường", 0, "06:05"),
            ("VN1007", "Khánh", "Vàng", 120000, "07:05")]


def check_tier(text):
    """Chuẩn hóa hạng thẻ (không phân biệt hoa thường, bỏ khoảng trắng thừa); trả tên đúng trong TIERS."""
    normalized = " ".join(text.strip().split()).lower()
    for tier in TIERS:
        if tier.lower() == normalized:
            return tier
    raise ValueError("Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường")


def add_passenger(waitlist, code, name, tier_text, points_text, time_text):
    """Thêm hành khách vào cuối danh sách chờ; trả mã. Kiểm tra theo thứ tự: mã, trùng mã, tên, hạng, điểm, giờ."""
    code_clean = code.strip().upper()
    if len(code_clean) != 6 or not code_clean.startswith("VN") or not code_clean[2:].isdigit():
        raise ValueError("Mã hành khách phải có dạng VN và 4 chữ số")

    for row in waitlist:
        if row[0] == code_clean:
            raise ValueError(f"Hành khách đã trong danh sách chờ: {code_clean}")

    name_clean = " ".join(name.strip().split())
    if not name_clean:
        raise ValueError("Tên hành khách không được để trống")

    tier = check_tier(tier_text)

    points_str = points_text.strip()
    try:
        points = int(points_str)
    except ValueError:
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")
    if points < 0 or points > 10000000:
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")

    time_clean = time_text.strip()
    parts = time_clean.split(":")
    if len(parts) != 2 or len(parts[0]) != 2 or len(parts[1]) != 2 or not (parts[0].isdigit() and parts[1].isdigit()):
        raise ValueError("Giờ check-in phải có dạng HH:MM")
    hh, mm = int(parts[0]), int(parts[1])
    if hh < 0 or hh > 23 or mm < 0 or mm > 59:
        raise ValueError("Giờ check-in phải có dạng HH:MM")

    waitlist.append((code_clean, name_clean, tier, points, time_clean))
    return code_clean


def priority_list(waitlist):
    """List MỚI theo thứ tự ưu tiên: hạng thẻ cao trước, điểm cao trước, check-in sớm trước, mã nhỏ trước.

    Một lần sorted với khóa tuple; hạng thẻ so bằng TIER_RANK, không so chuỗi tên hạng; không sửa waitlist.
    """
    return sorted(waitlist, key=lambda r: (TIER_RANK[r[2]], -r[3], r[4], r[0]))


def upgrade(waitlist, seats_text):
    """Cấp k ghế hạng Thương gia cho k người đầu danh sách ưu tiên: xóa họ khỏi waitlist, trả list người được cấp."""
    if not waitlist:
        raise ValueError("Danh sách chờ đang trống")

    n = len(waitlist)
    seats_str = seats_text.strip()
    try:
        k = int(seats_str)
    except ValueError:
        raise ValueError(f"Số ghế phải từ 1 đến {n}")
    if k < 1 or k > n:
        raise ValueError(f"Số ghế phải từ 1 đến {n}")

    upgraded = priority_list(waitlist)[:k]
    upgraded_codes = {row[0] for row in upgraded}
    # Xóa những người được nâng hạng khỏi waitlist, giữ nguyên thứ tự đăng ký của người còn lại
    waitlist[:] = [row for row in waitlist if row[0] not in upgraded_codes]
    return upgraded
