---
unit: cong_nghe_dien_dien_tu_12
lesson_id: b21
toc_path:
  - "Phần hai. Công nghệ điện tử"
  - "Chương VIII. Điện tử số"
  - "Bài 21. Tín hiệu số và các cổng logic cơ bản"
source_file: "SGK Cong nghe 12 Cong nghe dien dien tu - KNTT.pdf"
pdf_pages: [114, 119]
lesson_type: ly_thuyet
status: verified
---

<!-- pdf:114 -->
# BÀI 21: TÍN HIỆU SỐ VÀ CÁC CỔNG LOGIC CƠ BẢN

## 🎯 Sau khi học xong bài này, em sẽ:

Vẽ được kí hiệu, trình bày được công dụng và nhận biết được một số cổng logic cơ bản.

## 🔴 Khởi động

![Hình 21.1](img/H12-cong_nghe_dien_dien_tu-b21-01.png)

Hình 21.1

*Quan sát Hình 21.1 và lập bảng các trạng thái đèn $Đ_1$ và $Đ_2$ (sáng/tối) khi các khoá $K_1$ và $K_2$ đóng/mở.*
<!-- ocr-ok: đối chiếu ảnh trang 114, chữ in nghiêng trên nền có dấu chìm nên OCR nhận sai -->

## I – TÍN HIỆU SỐ VÀ CÁC THAM SỐ ĐẶC TRƯNG

### 1. Khái niệm tín hiệu số

**Tín hiệu số** là một chuỗi các tín hiệu rời rạc, có biên độ không đổi trong một khoảng thời gian nhất định (Hình 21.2).

![Hình 21.2](img/H12-cong_nghe_dien_dien_tu-b21-02.png)

Hình 21.2. Tín hiệu số

<!-- term: Tín hiệu số -->
Tín hiệu số có đặc điểm: Ít bị ảnh hưởng bởi nhiễu, dễ dàng khôi phục bằng cách sử dụng bộ lặp hoặc các bộ khuếch đại. Tín hiệu số được sử dụng phổ biến trong máy tính và các thiết bị kĩ thuật số, cho phép nhiều người dùng đồng thời, có thể nén, xử lí, mã hoá và bảo mật tốt hơn tín hiệu tương tự.

<!-- pdf:115 -->
### 2. Các tham số đặc trưng của tín hiệu số

**a) Bit và mức điện áp**

<!-- term: Bit -->
Trong tín hiệu số, **bit** (0 hoặc 1) thường được biểu diễn bằng một mức điện áp (ví dụ mức thấp 0 V cho bit 0 và mức cao 5 V cho bit 1).

![Hình 21.3](img/H12-cong_nghe_dien_dien_tu-b21-03.png)

Hình 21.3. Bit và mức điện áp biểu diễn cho bit

**b) Tốc độ bit và khoảng bit**

**Tốc độ bit** là số bit trên 1 giây, kí hiệu là $R$, đơn vị là bit/giây (bit/s).

**Khoảng bit** (nghịch đảo của tốc độ bit) là thời gian kéo dài của một bit, kí hiệu là $T_b$, được tính theo công thức: $T_b = \frac{1}{R}$, đơn vị là giây.

Hình 21.4 trình bày tốc độ bit và khoảng bit của một tín hiệu số.

![Hình 21.4](img/H12-cong_nghe_dien_dien_tu-b21-04.png)

Hình 21.4. Tốc độ bit và khoảng bit

## II – KHÁI NIỆM CỔNG LOGIC

## ❓ Khám phá

Trong Hình 21.1, nếu quy ước trạng thái của các khoá K khi đóng là 1 và khi ngắt là 0; trạng thái của bóng đèn khi sáng là 1 và khi tắt là 0. Hãy hoàn thiện trạng thái của bóng đèn $Đ_1$ và $Đ_2$ tuỳ theo trạng thái của các khoá K trong hai bảng sau:

**Bảng 21.1.** *$K_1$ và $K_2$ mắc song song*

| $K_1$ | $K_2$ | $Đ_1$ |
|---|---|---|
| 0 | 0 | ? |
| 0 | 1 | ? |
| 1 | 0 | ? |
| 1 | 1 | ? |

**Bảng 21.2.** *$K_1$ và $K_2$ mắc nối tiếp*
<!-- ocr-ok: đối chiếu ảnh trang 115, OCR đọc nhầm "nối" thành "ni" và kí hiệu chỉ số dưới -->

| $K_1$ | $K_2$ | $Đ_2$ |
|---|---|---|
| 0 | 0 | ? |
| 0 | 1 | ? |
| 1 | 0 | ? |
| 1 | 1 | ? |

**Cổng logic** là một mạch điện thực hiện chức năng của một hàm logic (hàm Boole). Mỗi cổng logic thực hiện một phép toán đại số logic trên một hoặc nhiều lối vào để tạo ra một kết quả logic duy nhất ở đầu ra.

<!-- pdf:116 -->
## 💡 Thông tin bổ sung

- **Đại số logic** được nhà toán học người Anh George Boole đề xuất vào năm 1847, đây là công cụ toán học được dùng trong hệ thống đếm nhị phân.
- Với đại số logic, các hàm và các biến chỉ nhận một trong hai giá trị **0** hoặc **1**. Hai giá trị này biểu diễn hai trạng thái logic **đúng** hoặc **sai**, điện áp cao (**$V_H$**) hoặc thấp (**$V_L$**), công tắc **đóng** hoặc **ngắt**, **có** hoặc **không** có dòng điện chạy trong mạch,...
- Đại số logic có ba phép toán cơ bản là phép cộng logic, phép nhân logic và phép phủ định.
- **Bảng chân lí**: là bảng mô tả quan hệ giữa biến logic đầu ra với các biến logic đầu vào theo một hàm logic nào đó.

![Hình 21.5](img/H12-cong_nghe_dien_dien_tu-b21-05.png)

Hình 21.5. George Boole (1815 – 1864)

## III – MỘT SỐ CỔNG LOGIC CƠ BẢN
<!-- ocr-ok: đối chiếu ảnh trang 116, OCR đọc nhầm phông tiêu đề "CỔNG LOGIC" -->

### 1. Cổng OR

- Hàm logic:

$y = x_1 + x_2$

- Kí hiệu logic (Hình 21.6):

![Hình 21.6](img/H12-cong_nghe_dien_dien_tu-b21-06.png)

Hình 21.6. Kí hiệu cổng OR

**Bảng 21.3.** *Bảng chân lí của cổng OR*

| $x_1$ | $x_2$ | $y$ |
|---|---|---|
| 0 | 0 | 0 |
| 1 | 0 | 1 |
| 0 | 1 | 1 |
| 1 | 1 | 1 |

<!-- term: Cổng OR -->
Khi ít nhất một trong hai lối vào $x_1$ và $x_2$ bằng 1 thì lối ra $y$ bằng 1. Còn khi cả hai lối vào bằng 0 thì lối ra bằng 0. Trên thực tế, khi chế tạo các cổng OR, người ta tích hợp nhiều cổng trên một IC. Ví dụ IC 74LS32 có 4 cổng OR (Hình 21.7).

![Hình 21.7](img/H12-cong_nghe_dien_dien_tu-b21-07.png)

Hình 21.7. Sơ đồ chân và IC tích hợp 4 cổng OR (IC 74LS32)

<!-- term: Cổng OR -->
Công dụng của cổng OR: Cổng OR được sử dụng trong việc cộng logic hai hoặc nhiều tín hiệu đầu vào thành một tín hiệu đầu ra và tạo ra kết quả logic phức tạp từ các tín hiệu đơn giản như mạch cộng tín hiệu, mạch điều khiển đóng ngắt,...

## ✏️ Luyện tập

Vẽ sơ đồ logic của hàm $y = (x_1 + x_2) + x_3$ sử dụng kí hiệu logic trong Hình 21.6.

<!-- pdf:117 -->
### 2. Cổng AND

- Hàm logic:

$y = x_1 \cdot x_2$

- Kí hiệu logic (Hình 21.8):

![Hình 21.8](img/H12-cong_nghe_dien_dien_tu-b21-08.png)

Hình 21.8. Kí hiệu cổng AND

**Bảng 21.4.** *Bảng chân lí của cổng AND*

| $x_1$ | $x_2$ | $y$ |
|---|---|---|
| 0 | 0 | 0 |
| 1 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 1 | 1 |

<!-- term: Cổng AND -->
Khi cả hai lối vào $x_1$ và $x_2$ bằng 1 thì lối ra bằng 1. Còn khi ít nhất một trong hai lối vào bằng 0 thì lối ra bằng 0. Trên thực tế, khi chế tạo các cổng AND, người ta tích hợp nhiều cổng trên một IC. Ví dụ IC 74LS08 có 4 cổng AND (Hình 21.9).

![Hình 21.9](img/H12-cong_nghe_dien_dien_tu-b21-09.png)

Hình 21.9. Sơ đồ chân và IC tích hợp 4 cổng AND (IC 74LS08)

<!-- term: Cổng AND -->
Công dụng của cổng AND: Cổng AND được sử dụng trong việc nhân logic hai hoặc nhiều tín hiệu đầu vào thành một tín hiệu đầu ra và tạo ra kết quả logic phức tạp từ các tín hiệu đơn giản như mạch nhân tín hiệu, mạch điều khiển đóng/ngắt.

### 3. Cổng NOT

- Hàm logic:

$y = \overline{x}$

- Kí hiệu logic (Hình 21.10):

![Hình 21.10](img/H12-cong_nghe_dien_dien_tu-b21-10.png)

Hình 21.10. Kí hiệu cổng NOT

**Bảng 21.5.** *Bảng chân lí của cổng NOT*

| $x$ | $y = \overline{x}$ |
|---|---|
| 0 | 1 |
| 1 | 0 |

<!-- term: Cổng NOT -->
Lối ra $y$ luôn có trạng thái ngược (đảo) với lối vào $x$. Trên thực tế, khi chế tạo các cổng NOT, người ta tích hợp nhiều cổng trên một IC. Ví dụ IC 74LS04 có 6 cổng NOT (Hình 21.11).

<!-- term: Cổng NOT -->
Công dụng của cổng NOT: Cổng NOT thường được sử dụng để đảo ngược trạng thái tín hiệu đầu vào hoặc điều khiển các tín hiệu logic trong mạch điện tử, mạch cảm biến,...

![Hình 21.11](img/H12-cong_nghe_dien_dien_tu-b21-11.png)

Hình 21.11. Sơ đồ chân và IC tích hợp 6 cổng NOT (IC 74LS04)

<!-- pdf:118 -->
### 4. Cổng NOR

- Hàm logic:

$y = \overline{x_1 + x_2}$

- Kí hiệu logic (Hình 21.12):

![Hình 21.12](img/H12-cong_nghe_dien_dien_tu-b21-12.png)

Hình 21.12. Kí hiệu cổng NOR

**Bảng 21.6.** *Bảng chân lí của cổng NOR*

| $x_1$ | $x_2$ | $y$ |
|---|---|---|
| 0 | 0 | 1 |
| 1 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 1 | 0 |

<!-- term: Cổng NOR -->
Cổng NOR có thể được thiết lập bằng cách mắc nối tiếp một cổng OR với một cổng NOT (Hình 21.13).

![Hình 21.13](img/H12-cong_nghe_dien_dien_tu-b21-13.png)

Hình 21.13. Cấu tạo cổng NOR từ OR và NOT

<!-- term: Cổng NOR -->
Khi ít nhất một trong hai lối vào $x_1$ và $x_2$ bằng 1 thì lối ra $y$ bằng 0. Còn khi cả hai lối vào bằng 0 thì lối ra bằng 1. Trên thực tế, khi chế tạo các cổng NOR, người ta tích hợp nhiều cổng trên một IC. Ví dụ IC 74LS02 có 4 cổng NOR (Hình 21.14).

![Hình 21.14](img/H12-cong_nghe_dien_dien_tu-b21-14.png)

Hình 21.14. Sơ đồ chân và IC tích hợp 4 cổng NOR (IC 74LS02)

<!-- term: Cổng NOR -->
Công dụng của cổng NOR: Cổng NOR được sử dụng để đảo ngược trạng thái của mạch cộng logic hoặc điều khiển các tín hiệu logic trong mạch điện tử, mạch cảm biến,...

### 5. Cổng NAND

- Hàm logic:

$y = \overline{x_1 \cdot x_2}$

- Kí hiệu logic (Hình 21.15):

![Hình 21.15](img/H12-cong_nghe_dien_dien_tu-b21-15.png)

Hình 21.15. Kí hiệu cổng NAND

**Bảng 21.7.** *Bảng chân lí của cổng NAND*

| $x_1$ | $x_2$ | $y$ |
|---|---|---|
| 0 | 0 | 1 |
| 1 | 0 | 1 |
| 0 | 1 | 1 |
| 1 | 1 | 0 |

<!-- pdf:119 -->
<!-- term: Cổng NAND -->
Cổng NAND có thể được tạo ra bằng cách mắc nối tiếp một cổng AND với một cổng NOT (Hình 21.16).

![Hình 21.16](img/H12-cong_nghe_dien_dien_tu-b21-16.png)

Hình 21.16. Cấu tạo cổng NAND từ AND và NOT

<!-- term: Cổng NAND -->
Khi cả hai lối vào $x_1$ và $x_2$ bằng 1 thì lối ra bằng 0. Còn khi ít nhất một trong hai lối vào bằng 0 thì lối ra bằng 1. Trên thực tế, khi chế tạo các cổng NAND, người ta tích hợp nhiều cổng trên một IC. Ví dụ IC 74LS00 có 4 cổng NAND (Hình 21.17).

![Hình 21.17](img/H12-cong_nghe_dien_dien_tu-b21-17.png)

Hình 21.17. Sơ đồ chân và IC tích hợp 4 cổng NAND (IC 74LS00)

<!-- term: Cổng NAND -->
Công dụng của cổng NAND: Cổng NAND được sử dụng để đảo ngược trạng thái của mạch nhân logic hoặc điều khiển các tín hiệu logic trong mạch điện tử, mạch cảm biến,...

## ✏️ Luyện tập

1. Quan sát Hình 21.18, viết hàm logic và bảng chân lí của hàm $Y$ theo $x_1$ và $x_2$.

![Hình 21.18](img/H12-cong_nghe_dien_dien_tu-b21-18.png)

Hình 21.18. Sơ đồ hàm logic Y

2. Cho hàm logic $y = \overline{A} + BC$ hãy vẽ sơ đồ của hàm logic này sử dụng các cổng logic cơ bản đã học ở trên.

## 🚀 Vận dụng

Cho sơ đồ của hàm logic $Y$ như Hình 21.19. Hãy xác định trạng thái lối ra của $Y$ theo các lối vào $A, B, C$ cho trong bảng dưới đây:

| Lối vào | | | Lối ra |
|---|---|---|---|
| A | B | C | Y |
| 0 | 0 | 0 | ? |
| 1 | 1 | 1 | ? |
<!-- ocr-ok: đối chiếu ảnh trang 119, OCR bỏ sót hai hàng số liệu trong bảng Vận dụng -->

![Hình 21.19](img/H12-cong_nghe_dien_dien_tu-b21-19.png)

Hình 21.19. Sơ đồ logic của hàm Y

## 📷 Danh sách hình trong bài

| Mã hình | Trang PDF | Vị trí | Chú thích |
|---|---|---|---|
| H12-cong_nghe_dien_dien_tu-b21-01 | 114 | Khởi động | Hình 21.1 |
| H12-cong_nghe_dien_dien_tu-b21-02 | 114 | Mục I.1 | Hình 21.2. Tín hiệu số |
| H12-cong_nghe_dien_dien_tu-b21-03 | 115 | Mục I.2.a | Hình 21.3. Bit và mức điện áp biểu diễn cho bit |
| H12-cong_nghe_dien_dien_tu-b21-04 | 115 | Mục I.2.b | Hình 21.4. Tốc độ bit và khoảng bit |
| H12-cong_nghe_dien_dien_tu-b21-05 | 116 | Thông tin bổ sung | Hình 21.5. George Boole (1815 – 1864) |
| H12-cong_nghe_dien_dien_tu-b21-06 | 116 | Mục III.1 | Hình 21.6. Kí hiệu cổng OR |
| H12-cong_nghe_dien_dien_tu-b21-07 | 116 | Mục III.1 | Hình 21.7. Sơ đồ chân và IC tích hợp 4 cổng OR (IC 74LS32) |
| H12-cong_nghe_dien_dien_tu-b21-08 | 117 | Mục III.2 | Hình 21.8. Kí hiệu cổng AND |
| H12-cong_nghe_dien_dien_tu-b21-09 | 117 | Mục III.2 | Hình 21.9. Sơ đồ chân và IC tích hợp 4 cổng AND (IC 74LS08) |
| H12-cong_nghe_dien_dien_tu-b21-10 | 117 | Mục III.3 | Hình 21.10. Kí hiệu cổng NOT |
| H12-cong_nghe_dien_dien_tu-b21-11 | 117 | Mục III.3 | Hình 21.11. Sơ đồ chân và IC tích hợp 6 cổng NOT (IC 74LS04) |
| H12-cong_nghe_dien_dien_tu-b21-12 | 118 | Mục III.4 | Hình 21.12. Kí hiệu cổng NOR |
| H12-cong_nghe_dien_dien_tu-b21-13 | 118 | Mục III.4 | Hình 21.13. Cấu tạo cổng NOR từ OR và NOT |
| H12-cong_nghe_dien_dien_tu-b21-14 | 118 | Mục III.4 | Hình 21.14. Sơ đồ chân và IC tích hợp 4 cổng NOR (IC 74LS02) |
| H12-cong_nghe_dien_dien_tu-b21-15 | 118 | Mục III.5 | Hình 21.15. Kí hiệu cổng NAND |
| H12-cong_nghe_dien_dien_tu-b21-16 | 119 | Mục III.5 | Hình 21.16. Cấu tạo cổng NAND từ AND và NOT |
| H12-cong_nghe_dien_dien_tu-b21-17 | 119 | Mục III.5 | Hình 21.17. Sơ đồ chân và IC tích hợp 4 cổng NAND (IC 74LS00) |
| H12-cong_nghe_dien_dien_tu-b21-18 | 119 | Luyện tập | Hình 21.18. Sơ đồ hàm logic Y |
| H12-cong_nghe_dien_dien_tu-b21-19 | 119 | Vận dụng | Hình 21.19. Sơ đồ logic của hàm Y |
