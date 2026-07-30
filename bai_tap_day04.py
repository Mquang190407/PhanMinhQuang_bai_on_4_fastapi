raw_registers = [
    {"name": " Nguyen Van An ", "email": "an.nguyen@gmail.com", "phone": "0987654321"},
    {"name": "Tran Thi Bich", "email": "bich_gmail.com", "phone": "0912345678"},
    {"name": "Le Hoang Cuong", "email": "cuong@rikkei.edu.vn", "phone": "0123456789"},
    {"name": " Pham Minh Dung ", "email": "dung@gmail.com ", "phone": "0355667788"}
]

orders = [
    {"id": "DH01", "total": "12500000", "discount_code": "VIP10", "is_vip": True},
    {"id": "DH02", "total": "450000", "discount_code": "INVALID", "is_vip": False},
    {"id": "DH03", "total": "ABC_ERROR", "discount_code": "", "is_vip": False},
    {"id": "DH04", "total": "8500000", "discount_code": "VIP20", "is_vip": True}
]

# Bài1
def validate_registration_input(name, email, phone):
    clean_name = name.strip()
    clean_email = email.strip().lower()
    clean_phone = phone.strip()
    valid_prefixes = ("03", "05", "07", "08", "09")
    is_email_valid = "@" in clean_email
    is_phone_valid = len(clean_phone) == 10 and clean_phone.isdigit() and clean_phone.startswith(valid_prefixes)

    if not is_email_valid:
        status = "KHÔNG HỢP LỆ (Thiếu '@')"
    elif not is_phone_valid:
        status = "KHÔNG HỢP LỆ (Sai đầu số VN)"
    else:
        status = "HỢP LỆ"
    return clean_name, clean_email, clean_phone, status

print("BÁO CÁO CHUẨN HÓA & VALIDATE THÔNG TIN ĐĂNG KÝ")
for i in range(len(raw_registers)):
    register = raw_registers[i]
    name, email, phone, status = validate_registration_input(register["name"], register["email"], register["phone"])
    print(f"[{i + 1}] {name} | Email: {email} | SĐT: {phone} -> Trạng thái: {status}")

# Bài2
def safe_process_invoice(order_id, raw_total, discount_code, is_vip):
    try:
        subtotal = float(raw_total)
        discount_rate = 0

        if is_vip and discount_code == "VIP10":
            discount_rate = 0.10
        elif is_vip and discount_code == "VIP20":
            discount_rate = 0.20

        discount_amount = subtotal * discount_rate
        subtotal_after_discount = subtotal - discount_amount
        vat = subtotal_after_discount * 0.10
        final_total = subtotal_after_discount + vat
        tier = "HÓA ĐƠN LỚN (VIP)" if final_total >= 10000000 else "HÓA ĐƠN THƯỜNG"

        if discount_amount > 0:
            print(f"[{order_id}] Tiền hàng: {subtotal:,.0f} | CK ({discount_code}): {discount_amount:,.0f} | VAT 10%: {vat:,.0f} -> Tổng: {final_total:,.0f} VNĐ [{tier}]")
        else:
            print(f"[{order_id}] Tiền hàng: {subtotal:,.0f} | CK: 0 | VAT 10%: {vat:,.0f} -> Tổng: {final_total:,.0f} VNĐ [{tier}]")
    except ValueError:
        print(f"Xử lý lỗi [{order_id}]: Số tiền '{raw_total}' không hợp lệ! Bỏ qua đơn hàng.")

print("\nBÁO CÁO XỬ LÝ HÓA ĐƠN AN TOÀN (TRY-EXCEPT & VAT)")
for order in orders:
    safe_process_invoice(order["id"], order["total"], order["discount_code"], order["is_vip"])