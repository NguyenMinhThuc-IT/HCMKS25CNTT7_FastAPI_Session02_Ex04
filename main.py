from fastapi import FastAPI

app = FastAPI(title="Hệ thống quản lý Nhà sách - API Tồn kho")

# Khai báo danh sách dữ liệu bao gồm cả bẫy dữ liệu theo yêu cầu đề bài
books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20},
    {"id": 6, "title": "Java Basic"},               # Bẫy: Thiếu quantity
    {"id": 7, "title": "Spring Boot", "quantity": -2} # Bẫy: Quantity âm
]

@app.get("/books/low-stock", tags=["Thủ kho"], summary="Lấy danh sách sách sắp hết hàng")
def get_low_stock_books():
    low_stock_books = []
    
    for book in books:
        # Bẫy 1: Nếu sách bị thiếu trường quantity -> bỏ qua
        if "quantity" not in book:
            continue
            
        # Bẫy 2: Nếu sách có quantity âm -> dữ liệu không hợp lệ -> bỏ qua
        if book["quantity"] < 0:
            continue
            
        # Quy tắc nghiệp vụ: quantity <= 5 là sắp hết hàng
        if book["quantity"] <= 5:
            low_stock_books.append(book)
            
    # Ràng buộc: Xử lý trường hợp không có sách nào sắp hết hàng
    if not low_stock_books:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }
        
    # Trả về kết quả mong đợi khi tìm thấy dữ liệu hợp lệ
    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": low_stock_books
    }