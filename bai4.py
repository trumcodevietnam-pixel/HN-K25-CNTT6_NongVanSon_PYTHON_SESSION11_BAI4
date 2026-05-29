
# (1) PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP

# 1. INPUT / OUTPUT:
#    - Input: choice (str), product_id (str), quantity_input (str -> int).
#    - Output: Danh sách kho kèm trạng thái, biên lai thanh toán, báo cáo doanh thu 
#      (tổng tiền + best seller) hoặc các thông báo lỗi/thành công.

# 2. ĐỀ XUẤT GIẢI PHÁP:
#    - Chuẩn hóa mã (Bẫy 1): Dùng .strip().upper() loại bỏ khoảng trắng và viết hoa.
#    - Check tồn tại (Bẫy 2): Duyệt vòng lặp tìm kiếm sản phẩm qua mã đã chuẩn hóa.
#    - Validate số (Bẫy 3): Dùng .isdigit() và check <= 0 để chặn chữ, số âm, số 0.
#    - Check hạn mức (Bẫy 4): So sánh số lượng mua trực tiếp với thuộc tính quantity.
#    - Sai menu (Bẫy 5): Dùng cấu trúc match-case với nhánh mặc định case _.

# 3. THIẾT KẾ THUẬT TOÁN (MÔ TẢ LUỒNG):
#    - Menu 1 (Xem): Duyệt mảng; rẽ nhánh gán trạng thái (0: Hết hàng, <=5: Sắp hết hàng, >5: Còn hàng).
#    - Menu 2 (Bán): Nhập mã -> Check tồn tại -> Nhập số lượng (check > 0 & <= tồn kho) -> Trừ quantity, cộng sold.
#    - Menu 3 (Nhập): Nhập mã -> Check tồn tại -> Nhập số lượng (check > 0) -> Cộng dồn vào quantity.
#    - Menu 4 (Doanh thu): Loop tính revenue = price * sold, tìm best_seller qua max(sold). Nếu tổng doanh thu = 0 báo trống.
#    - Menu 5 (Thoát): break vòng lặp True.


product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print('''
===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====
1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho
2. Bán sản phẩm cho khách hàng
3. Nhập thêm hàng vào kho
4. Xem báo cáo doanh thu
5. Thoát chương trình''')
    
    choice = input("Nhập lựa chọn: ").strip()
    print()
    
    match choice:
        case '1':
            if not product_list:
                print('Danh sách sản phẩm hiện đang trống.')
            else:
                print("Danh sách sản phẩm hiện tại:")
                for index, item in enumerate(product_list, start=1):
                    stock = item['quantity']
                    if stock == 0:
                        status = "Hết hàng"
                    elif stock <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"
                        
                    print(f"{index}. Mã SP: {item['product_id']} | Tên: {item['product_name']} | "
                          f"Giá: {item['price']} | Tồn kho: {item['quantity']} | "
                          f"Đã bán: {item['sold']} | Trạng thái: {status}")
        
        case '2':

            target_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
            
            product_found = None
            for item in product_list:
                if item['product_id'] == target_id:
                    product_found = item
                    break
                    
            if not product_found:
                print("Không tìm thấy sản phẩm cần bán")
                continue
                
            buy_quantity_str = input("Nhập số lượng khách mua: ").strip()
            if not buy_quantity_str.isdigit() or int(buy_quantity_str) <= 0:
                print("Số lượng mua không hợp lệ")
                continue
            buy_quantity = int(buy_quantity_str)
            
            if buy_quantity > product_found['quantity']:
                print("Số lượng trong kho không đủ để bán")
                continue
                
            product_found['quantity'] -= buy_quantity
            product_found['sold'] += buy_quantity
            total_payment = buy_quantity * product_found['price']
            
            print(f"-> Bán hàng thành công! Tổng tiền khách cần thanh toán: {total_payment} VND")
            
        case '3':
            target_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
            
            product_found = None
            for item in product_list:
                if item['product_id'] == target_id:
                    product_found = item
                    break
                    
            if not product_found:
                print("Không tìm thấy sản phẩm cần Nhập kho")
                continue
                
            import_quantity_str = input("Nhập số lượng nhập thêm: ").strip()
            if not import_quantity_str.isdigit() or int(import_quantity_str) <= 0:
                print("Số lượng Nhập kho không hợp lệ")
                continue
            import_quantity = int(import_quantity_str)
            
            product_found['quantity'] += import_quantity
            print(f"-> Nhập kho thành công! Tồn kho mới của sản phẩm {target_id} là: {product_found['quantity']}")
            
        case '4':
            total_store_revenue = 0
            max_sold_quantity = 0
            best_selling_product = ""
            
            report_items = []
            for index, item in enumerate(product_list, start=1):
                item_revenue = item['price'] * item['sold']
                total_store_revenue += item_revenue
                
                report_items.append(f"{index}. {item['product_name']} | Đã bán: {item['sold']} | Doanh thu: {item_revenue}")
                
                if item['sold'] > max_sold_quantity:
                    max_sold_quantity = item['sold']
                    best_selling_product = item['product_name']
            
            if total_store_revenue == 0:
                print("Chưa có doanh thu phát sinh.")
            else:
                print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
                for line in report_items:
                    print(line)
                print()
                print(f"Tổng doanh thu: {total_store_revenue}")
                print(f"Sản phẩm bán chạy nhất: {best_selling_product}")
                
        case '5':
            print("Thoát chương trình.")
            break
            
        case _:
            print('"Lựa chọn không hợp lệ", vui lòng nhập lại!')