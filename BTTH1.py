inventory_stock = 100
total_revenue = 0.0

def add_stock(amount):
    """
    Hàm nhập thêm hàng vào kho.
    Tham số:
        amount (int): số lượng tồn kho hiện tại.
    Trả về:
        int: tồn kho mới sau khi nhập hàng.
    """
    print(" ----- Nhập Hàng ------")
    try:
        quantity = int(input("Nhập số lượng muốn thêm: "))
    except ValueError:
        print("Lỗi! Phải nhập số nguyên.")
        return amount
    if quantity <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
    else:
        amount += quantity
        print(f"Đã thành công nhập {quantity} sản phẩm")
    print(f"Tồn kho hiện tại: {amount}")
    return amount

def process_sale(quantity, inventory_stock):
    """
    Hàm kiểm tra kho trước khi bán hàng.
    Tham số:
        quantity (int): số lượng muốn bán.
        inventory_stock (int): số lượng tồn kho hiện tại.
    Trả về:
        bool: True nếu đủ hàng, False nếu không đủ.
    """
    if quantity <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return False
    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}")
        return False
    return True

def calculate_final_price(quantity, price):
    total = quantity * price
    discount = 0
    if total >= 1000:
        discount = total * 0.1
    after_discount = total - discount
    vat = after_discount * 0.08
    final_total = after_discount + vat
    print(f""" 
--- Hoá đơn chi tiết ----
Số lượng: {quantity} | Đơn Giá: ${price}
Tạm Tính: ${total}
Giảm Giá (10%): ${discount} 
Thuế VAT (8%): ${vat}
Tổng thanh toán: ${final_total}
Đã bán thành công !
""")
    return final_total

def print_report(inventory_stock, total_revenue):
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue}")

def main():
    inventory_stock = 100
    total_revenue = 0.0

    while True:
        print("""
========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================
""")
        try:
            choice = int(input("Chọn chức năng (1-4): "))
        except ValueError:
            print("Phải là số nguyên!")
            continue

        match choice:
            case 1:
                inventory_stock = add_stock(inventory_stock)
            case 2:
                print("--- BÁN HÀNG ---")
                try:
                    quantity = int(input("Nhập số lượng mua: "))
                    price = float(input("Nhập đơn giá ($): "))
                except ValueError:
                    print("Lỗi Input")
                    continue
                if price <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue
                if not process_sale(quantity, inventory_stock):
                    continue
                inventory_stock -= quantity
                sale_total = calculate_final_price(quantity, price)
                total_revenue += sale_total
            case 3:
                print_report(inventory_stock, total_revenue)
            case 4:
                print("Lưu dữ liệu và thoát chương trình...")
                break
            case _:
                print("Nhập sai!")

main()
