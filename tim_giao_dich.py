"""Tra cứu giao dịch theo mã cho tổng đài chăm sóc khách hàng ví MoMo."""


def normalize(code):
    """Có sẵn. Chuẩn hóa mã giao dịch: bỏ khoảng trắng hai đầu, đổi sang chữ in hoa."""
    return code.strip().upper()


def find_transaction(codes, target, index=0):
    """Vị trí (bắt đầu từ 0) của giao dịch đầu tiên, tính từ vị trí index, có mã bằng target sau khi chuẩn hóa; không có thì -1."""
    # Trường hợp cơ sở: đã duyệt hết danh sách hoặc mã cần tìm trống
    if index >= len(codes) or not normalize(target):
        return -1
    # Trường hợp cơ sở: phần tử tại index khớp với target sau khi chuẩn hóa
    if normalize(codes[index]) == normalize(target):
        return index
    # Phần ghép: tiếp tục tìm ở phần còn lại từ vị trí index + 1
    return find_transaction(codes, target, index + 1)


def count_matches(codes, target, index=0):
    """Số giao dịch, tính từ vị trí index, có mã bằng target sau khi chuẩn hóa."""
    # Trường hợp cơ sở: đã duyệt hết danh sách hoặc mã cần tìm trống
    if index >= len(codes) or not normalize(target):
        return 0
    # Phần ghép: cộng 1 nếu phần tử tại index khớp (0 nếu không) với số lần xuất hiện từ index + 1
    current_match = 1 if normalize(codes[index]) == normalize(target) else 0
    return current_match + count_matches(codes, target, index + 1)


def search_message(codes, target):
    """Thông báo cho nhân viên tổng đài."""
    normalized_target = normalize(target)
    if not normalized_target:
        return "Mã giao dịch trống, vui lòng nhập lại."

    first_index = find_transaction(codes, normalized_target)
    if first_index == -1:
        return f"Không tìm thấy giao dịch {normalized_target}."

    line_number = first_index + 1
    total_matches = count_matches(codes, normalized_target)
    if total_matches > 1:
        return (
            f"Tìm thấy {normalized_target} ở dòng {line_number} "
            f"(mã xuất hiện {total_matches} lần, cần kiểm tra trùng)."
        )
    return f"Tìm thấy {normalized_target} ở dòng {line_number}."


if __name__ == "__main__":
    codes = ["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"]
    print(search_message(codes, "MM2403"))
    print(search_message(codes, "mm2405 "))
    print(search_message(codes, "MM2402"))
    print(search_message(codes, "MM9999"))
    print(search_message([], "MM2401"))
    print(search_message(codes, "   "))
