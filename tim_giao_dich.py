"""Tra cứu giao dịch theo mã cho tổng đài chăm sóc khách hàng ví MoMo."""


def normalize(code):
    """Có sẵn. Chuẩn hóa mã giao dịch: bỏ khoảng trắng hai đầu, đổi sang chữ in hoa."""
    return code.strip().upper()


def find_transaction(codes, target, index=0):
    """Tìm vị trí đầu tiên từ index; trả về -1 nếu không tìm thấy."""
    # Trường hợp cơ sở: đã đi qua hết danh sách.
    if index >= len(codes):
        return -1

    normalized_target = normalize(target)
    # Nếu mã tại vị trí hiện tại khớp, đây là vị trí đầu tiên cần tìm.
    if normalize(codes[index]) == normalized_target:
        return index

    # Ghép kết quả của phần còn lại, tăng index để tiến về trường hợp cơ sở.
    return find_transaction(codes, normalized_target, index + 1)


def count_matches(codes, target, index=0):
    """Đếm số giao dịch khớp từ index trở đi bằng đệ quy theo vị trí."""
    # Trường hợp cơ sở: không còn phần tử nào để đếm.
    if index >= len(codes):
        return 0

    normalized_target = normalize(target)
    current_match = 1 if normalize(codes[index]) == normalized_target else 0
    # Cộng kết quả phần tử hiện tại với số khớp trong phần còn lại.
    return current_match + count_matches(codes, normalized_target, index + 1)


def search_message(codes, target):
    """Tạo thông báo tra cứu cho nhân viên tổng đài."""
    normalized_target = normalize(target)
    if not normalized_target:
        return "Mã giao dịch trống, vui lòng nhập lại."

    position = find_transaction(codes, normalized_target)
    if position == -1:
        return f"Không tìm thấy giao dịch {normalized_target}."

    match_count = count_matches(codes, normalized_target)
    message = f"Tìm thấy {normalized_target} ở dòng {position + 1}"
    if match_count > 1:
        message += f" (mã xuất hiện {match_count} lần, cần kiểm tra trùng)"
    return message + "."


if __name__ == "__main__":
    codes = ["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"]
    print(search_message(codes, "MM2403"))
    print(search_message(codes, "mm2405 "))
    print(search_message(codes, "MM2402"))
    print(search_message(codes, "MM9999"))
    print(search_message([], "MM2401"))
    print(search_message(codes, "   "))
