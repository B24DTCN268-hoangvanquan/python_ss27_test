from tabulate import tabulate
class Product:
    def __init__(self, id , name , price , quantity_sold , discount ):
        self.id = id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        self.total_revenue = 0
        self.revenue_type = ""
        self.calculate_revenue()
        self.classify_revenue()

    def calculate_revenue(self):
        revenue = self.price * self.quantity_sold - self.discount
        self.total_revenue = 0 if revenue < 0 else revenue

    def classify_revenue(self):
        revenue = self.total_revenue
        if revenue < 5_000_000:
            self.revenue_type = "Thấp"
        elif revenue < 20_000_000:
            self.revenue_type = "Trung bình"
        elif revenue < 50_000_000:
            self.revenue_type = "Khá"
        else:
            self.revenue_type = "Cao"
class ProductManager:
    def __init__(self):
        self.products = [
            Product('SP001', 'Laptop Dell', 15_000_000, 3, 2_000_000),
            Product('SP002', 'Chuột Logitech', 350_000, 20, 500_000),
            Product('SP003', 'Bàn phím cơ AKKO', 1_200_000, 10, 1_000_000),
            Product('SP004', 'Màn hình Samsung', 4_500_000, 5, 0),
            Product('SP005', 'Tai nghe Sony', 2_500_000, 1, 0)
        ]

    def find_by_id(self, product_id):
        for product in self.products:
            if product.id == product_id:
                return product
        return None

    def show_all(self):
        if not self.products:
            print("Danh sách sản phẩm đang rỗng!")
            return
        data = []

        for product in self.products:
            data.append([product.id,product.name,f"{product.price:,}",product.quantity_sold,f"{product.discount:,}",f"{product.total_revenue:,}",product.revenue_type])
        print(tabulate(data,headers=["Mã SP","Tên sản phẩm","Giá bán","SL bán","Giảm giá","Doanh thu","Loại doanh thu"],tablefmt="grid"))


    def add_product(self):
        while True:
            product_id = input("Nhập mã sản phẩm: ").strip()
            if not product_id:
                print("Mã sản phẩm không được rỗng!")
                continue
            if self.find_by_id(product_id):
                print("Mã sản phẩm đã tồn tại!")
                continue
            break

        while True:
            name = input("Nhập tên sản phẩm: ").strip()
            if not name:
                print("Tên sản phẩm không được rỗng!")
                continue
            break
        
        while True:
            try:
                price = float(input("Nhập giá bán: "))
                if price < 0:
                    print("Giá bán phải >= 0!")
                    continue
                break
            except ValueError:
                print("Vui lòng nhập số hợp lệ!")
        
        while True:
            try:
                quantity = int(input("Nhập số lượng đã bán: "))
                if quantity < 0 or quantity > 10000:
                    print("Số lượng phải từ 0 đến 10000!")
                    continue
                break
            except ValueError:
                print("Vui lòng nhập số nguyên!")

        while True:
            try:
                discount = float(input("Nhập giảm giá: "))
                if discount < 0:
                    print("Giảm giá phải >= 0!")
                    continue
                break
            except ValueError:
                print("Vui lòng nhập số hợp lệ!")

        product = Product(product_id,name,price,quantity,discount)
        self.products.append(product)
        print("Thêm sản phẩm thành công.")

    def update_product(self):
        product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip()
        product = self.find_by_id(product_id)
        if not product:
            print("Không tìm thấy sản phẩm cần cập nhật!")
            return
        while True:
            try:
                price = float(input("Nhập giá bán mới: "))
                if price < 0:
                    print("Giá bán phải >= 0!")
                    continue
                break
            except ValueError:
                print("Vui lòng nhập số hợp lệ!")
        while True:
            try:
                quantity = int(input("Nhập số lượng bán mới: "))
                if quantity < 0 or quantity > 10000:
                    print("Số lượng phải từ 0 đến 10000!")
                    continue
                break
            except ValueError:
                print("Vui lòng nhập số nguyên!")
        while True:
            try:
                discount = float(input("Nhập giảm giá mới: "))
                if discount < 0:
                    print("Giảm giá phải >= 0!")
                    continue
                break
            except ValueError:
                print("Vui lòng nhập số hợp lệ!")

        product.price = price
        product.quantity_sold = quantity
        product.discount = discount
        product.calculate_revenue()
        product.classify_revenue()
        print("Cập nhật sản phẩm thành công!")

    def delete_product(self):
        product_id = input("Nhập mã sản phẩm cần xóa: ").strip()
        product = self.find_by_id(product_id)
        if not product:
            print("Không tìm thấy sản phẩm cần xóa!")
            return
        confirm = input("Bạn có chắc muốn xóa sản phẩm này không? (Y/N): ").strip()
        if confirm.lower() == "y":
            self.products.remove(product)
            print("Xóa sản phẩm thành công!")
        elif confirm.lower() == "n":
            print("Đã hủy thao tác xóa!")
        else:
            print("Lựa chọn không hợp lệ!")

    def search_product(self):
        keyword = input("Nhập từ khóa tìm kiếm: ").strip().lower()
        data = []
        for product in self.products:
            if keyword in product.name.lower():
                data.append([product.id,product.name,f"{product.price:,.0f}",product.quantity_sold,f"{product.discount:,.0f}",f"{product.total_revenue:,.0f}",product.revenue_type])
        if not data:
            print("Không tìm thấy sản phẩm phù hợp!")
            return

        print("\n===== KẾT QUẢ TÌM KIẾM =====")
        print(tabulate(data,headers=["Mã SP","Tên sản phẩm","Giá bán","SL bán","Giảm giá","Doanh thu","Loại doanh thu"],tablefmt="grid"))

    def statistics(self):
        if not self.products:
            print("Chưa có dữ liệu để thống kê!")
            return
        stats = {"Thấp": 0,"Trung bình": 0,"Khá": 0,"Cao": 0}
        for product in self.products:
            stats[product.revenue_type] += 1
        data = []
        for revenue_type, count in stats.items():
            data.append([revenue_type,count])
        print("\n===== THỐNG KÊ DOANH THU =====")
        print(tabulate(data,headers=["Phân loại doanh thu","Số lượng sản phẩm"],tablefmt="grid"))
def main():
    manager = ProductManager()

    while True:
        try:
            choice = int(input('''
================ MENU ================
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật sản phẩm
4. Xóa sản phẩm
5. Tìm kiếm sản phẩm
6. Thống kê doanh thu
7. Thoát
=====================================
Nhập lựa chọn của bạn: '''))

            match choice:
                case 1:
                    manager.show_all()
                case 2:
                    manager.add_product()
                case 3:
                    manager.update_product()
                case 4:
                    manager.delete_product()
                case 5:
                    manager.search_product()
                case 6:
                    manager.statistics()
                case 7:
                    print('Cảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!')
                    break
                case _:
                    print('Lựa chọn không hợp lệ, vui lòng nhập lại!')

        except ValueError:
            print("Vui lòng nhập một số từ 1 đến 7!")

if __name__ == '__main__':
    main()







