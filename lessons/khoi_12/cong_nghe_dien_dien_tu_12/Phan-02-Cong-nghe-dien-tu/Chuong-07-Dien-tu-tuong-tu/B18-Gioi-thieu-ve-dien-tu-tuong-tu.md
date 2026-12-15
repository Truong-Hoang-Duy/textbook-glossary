---
unit: cong_nghe_dien_dien_tu_12
lesson_id: b18
toc_path:
  - "Phần hai. Công nghệ điện tử"
  - "Chương VII. Điện tử tương tự"
  - "Bài 18. Giới thiệu về điện tử tương tự"
source_file: "SGK Cong nghe 12 Cong nghe dien dien tu - KNTT.pdf"
pdf_pages: [98, 102]
lesson_type: ly_thuyet
status: verified
---

<!-- pdf:98 -->

# BÀI 18: GIỚI THIỆU VỀ ĐIỆN TỬ TƯƠNG TỰ

## 🎯 Sau khi học xong bài này, em sẽ:

Trình bày được nội dung cơ bản về tín hiệu, một số mạch xử lí tín hiệu của điện tử tương tự.

## 🔴 Mở đầu

![Hình 18.1](img/H12-cong_nghe_dien_dien_tu-b18-01.png)

Hình 18.1

Khối xử lí tín hiệu có một tín hiệu vào và ba tín hiệu ra như Hình 18.1. Quan sát và so sánh các tín hiệu ra với tín hiệu vào.

## I – TÍN HIỆU TƯƠNG TỰ

## ❓ Khám phá

Quan sát và mô tả nội dung của Hình 18.2.

![Hình 18.2](img/H12-cong_nghe_dien_dien_tu-b18-02.png)

Hình 18.2. Chuyển đổi tín hiệu của microphone
<!-- ocr-ok: OCR đọc sai dấu Chuyên đồi -->

<!-- pdf:99 -->

**Tín hiệu tương tự** là tín hiệu có biên độ biến đổi liên tục theo thời gian. Tín hiệu tương tự được biểu diễn thông qua dòng điện hoặc điện áp, gọi chung là tín hiệu điện. Hình 18.3 biểu diễn đồ thị của tín hiệu điện áp tương tự.

![Hình 18.3](img/H12-cong_nghe_dien_dien_tu-b18-03.png)

Hình 18.3. Tín hiệu điện áp tương tự

Tín hiệu tương tự có hai loại tuần hoàn và không tuần hoàn. Tín hiệu tuần hoàn thông thường có dạng hình sin đặc trưng bởi biên độ, tần số, góc pha và lặp lại sau mỗi chu kì. Ngược lại, tín hiệu không tuần hoàn không có sự lặp lại. Hình 18.4 biểu diễn dạng của tín hiệu tuần hoàn và không tuần hoàn.

![Hình 18.4](img/H12-cong_nghe_dien_dien_tu-b18-04.png)

Hình 18.4. Đồ thị mô tả dạng tín hiệu (a) Tuần hoàn; b) Không tuần hoàn)

## 💡 Thông tin bổ sung

Các tín hiệu nói chung chuyển thành tín hiệu điện thông qua bộ biến đổi. Hình 18.5 biểu diễn cấu tạo của microphone điện động. Khi sóng âm truyền tới micro làm màng rung rung động, dẫn tới cuộn dây đồng dao động. Cuộn dây đồng đặt trong khe từ trường của nam châm vĩnh cửu khi dao động xuất hiện suất điện động tạo nên dòng điện xoay chiều.

![Hình 18.5](img/H12-cong_nghe_dien_dien_tu-b18-05.png)

Hình 18.5. Cấu tạo của microphone điện động

## II – MỘT SỐ MẠCH XỬ LÍ TÍN HIỆU TƯƠNG TỰ

## ❓ Khám phá

Quan sát và mô tả hoạt động của hệ thống truyền âm thanh tương tự trong Hình 18.6.

![Hình 18.6](img/H12-cong_nghe_dien_dien_tu-b18-06.png)

Hình 18.6. Hệ thống truyền âm thanh tương tự

<!-- pdf:100 -->

<!-- term: Mạch điện tử tương tự -->
Mạch điện tử tương tự được xây dựng từ các linh kiện điện tử cơ bản như: điện trở, tụ điện, cuộn cảm, diode, transistor, khuếch đại thuật toán,... và được sử dụng để xử lí các tín hiệu tương tự theo yêu cầu đề ra.

### 1. Mạch khuếch đại biên độ điện áp

<!-- term: Mạch khuếch đại biên độ điện áp -->
Mạch khuếch đại biên độ điện áp biến đổi biên độ tín hiệu lối ra lớn hơn biên độ tín hiệu lối vào. Hình 18.7 là mạch khuếch đại biên độ với phần tử khuếch đại là transistor T, điện trở $R_1$, $R_2$, $R_C$, $R_E$ thiết lập chế độ khuếch đại của transistor, biên độ $U_{ra}$ lớn hơn và ngược pha so với biên độ $U_{vào}$. Hệ số khuếch đại của mạch $A = \frac{U_{ra}}{U_{vào}}$, trong đó $U_{vào}$ là biên độ tín hiệu lối vào và $U_{ra}$ là biên độ tín hiệu lối ra.

Các ứng dụng khuếch đại thường gặp trong thực tế như máy tăng âm để khuếch đại biên độ của tín hiệu âm thanh, mạch khuếch đại tín hiệu điện áp từ các cảm biến, bộ khuếch đại tín hiệu truyền hình cáp để tăng cường tín hiệu bù đắp lại suy hao tín hiệu trong quá trình truyền đi xa qua cáp,...

![Hình 18.7](img/H12-cong_nghe_dien_dien_tu-b18-07.png)

Hình 18.7. Mạch khuếch đại biên độ điện áp (a) Sơ đồ mạch nguyên lí; b) Dạng tín hiệu)

### 2. Mạch điều chế biên độ

Tín hiệu mang thông tin thường có tần số thấp nên muốn truyền đi xa, phải sử dụng sóng mang tần số cao với khả năng bức xạ thành sóng điện từ để truyền đi xa. Quá trình biến đổi biên độ sóng mang theo tín hiệu mang thông tin được gọi là **điều chế biên độ**.

Hình 18.8 là mạch điều chế biên độ sử dụng transistor. Tín hiệu sóng mang $U_c$ qua biến áp TF1 và tín hiệu mang thông tin $U_m$ được đưa tới cực base của transistor. Mạch cộng hưởng $L_3C_3$ tại cực collector sẽ loại bỏ tín hiệu không cần thiết, đưa tín hiệu sóng mang có biên độ thay đổi theo $U_m$ (tín hiệu điều chế biên độ $U_{AM}$) qua biến áp TF2 tới lối ra.

![Hình 18.8](img/H12-cong_nghe_dien_dien_tu-b18-08.png)

Hình 18.8. Mạch điều chế biên độ (a) Sơ đồ mạch nguyên lí; b) Dạng tín hiệu)

<!-- pdf:101 -->

Hiện nay, điều chế biên độ được sử dụng trong các lĩnh vực thông tin liên lạc như trong bộ đàm cầm tay hai chiều, radio AM, radio VHF trên máy bay,...

## 💡 Thông tin bổ sung

Năm 1906, Reginald Fessenden, người Canada, (1866 – 1932) là người phát minh ra điều chế biên độ (AM).

Năm 1933, Edwin Howard Armstrong, (1980 – 1954) đã phát minh ra điều chế tần số (FM – tần số sóng mang thay đổi theo tín hiệu được điều chế).

AM và FM là hai kĩ thuật được sử dụng phổ biến trong đài phát thanh hiện nay.

![Hình 18.9](img/H12-cong_nghe_dien_dien_tu-b18-09.png)

Hình 18.9. Nhà khoa học Reginald Fessenden và Edwin Howard Armstrong (a) Reginald Fessenden; b) Edwin Howard Armstrong)

### 3. Mạch giải điều chế biên độ

<!-- term: Mạch giải điều chế biên độ -->
Tín hiệu điều chế biên độ được truyền tới nơi thu. Tại nơi thu, mạch giải điều chế biên độ sẽ khôi phục lại tín hiệu mang thông tin ban đầu.

Hình 18.10 là mạch giải điều chế biên độ sử dụng diode. Diode D thông ở nửa chu kì dương của tín hiệu $U_{AM}$, tụ C nạp tới giá trị điện áp đỉnh dương và phóng qua điện trở R tạo thành tín hiệu răng cưa $U_m$ có dạng giống với tín hiệu mang thông tin ban đầu.

![Hình 18.10](img/H12-cong_nghe_dien_dien_tu-b18-10.png)

Hình 18.10. Mạch giải điều chế biên độ (a) Sơ đồ mạch nguyên lí; b) Dạng tín hiệu)

<!-- pdf:102 -->

## ✏️ Luyện tập

1. Quan sát Hình 18.11 và cho biết tín hiệu nào là tín hiệu tương tự?

![Hình 18.11](img/H12-cong_nghe_dien_dien_tu-b18-11.png)

Hình 18.11. Biểu diễn dạng của một số tín hiệu

2. Chọn tín hiệu $U_m$ ở Hình 18.12a, Hình 18.12b kết hợp với tín hiệu $U_c$ ở Hình 18.12c để tạo thành tín hiệu $U_{AM}$ ở Hình 18.12d.

![Hình 18.12](img/H12-cong_nghe_dien_dien_tu-b18-12.png)

Hình 18.12. Tín hiệu điều chế biên độ

## 🚀 Vận dụng

Tìm hiểu và cho biết tên các kênh phát sóng AM, FM hiện nay của Đài tiếng nói Việt Nam.

## 💡 Kết nối nghề nghiệp

Xử lí tín hiệu là một trong các công việc rất quan trọng và hiện đang được nhiều công ti công nghệ lớn đầu tư và phát triển. Các **kĩ sư xử lí tín hiệu** là người được đào tạo về thu thập, phân tích và xử lí tín hiệu, đo lường, kĩ thuật điện, điện tử, kĩ thuật máy tính,...

## 📷 Danh sách hình trong bài

| Mã hình | Trang PDF | Vị trí | Chú thích |
|---|---|---|---|
| H12-cong_nghe_dien_dien_tu-b18-01 | 98 | Mở đầu | Hình 18.1 |
| H12-cong_nghe_dien_dien_tu-b18-02 | 98 | Mục I / Khám phá | Hình 18.2. Chuyển đổi tín hiệu của microphone |
| H12-cong_nghe_dien_dien_tu-b18-03 | 99 | Mục I | Hình 18.3. Tín hiệu điện áp tương tự |
| H12-cong_nghe_dien_dien_tu-b18-04 | 99 | Mục I | Hình 18.4. Đồ thị mô tả dạng tín hiệu |
| H12-cong_nghe_dien_dien_tu-b18-05 | 99 | Mục I / Thông tin bổ sung | Hình 18.5. Cấu tạo của microphone điện động |
| H12-cong_nghe_dien_dien_tu-b18-06 | 99 | Mục II / Khám phá | Hình 18.6. Hệ thống truyền âm thanh tương tự |
| H12-cong_nghe_dien_dien_tu-b18-07 | 100 | Mục II.1 | Hình 18.7. Mạch khuếch đại biên độ điện áp |
| H12-cong_nghe_dien_dien_tu-b18-08 | 100 | Mục II.2 | Hình 18.8. Mạch điều chế biên độ |
| H12-cong_nghe_dien_dien_tu-b18-09 | 101 | Mục II.2 / Thông tin bổ sung | Hình 18.9. Nhà khoa học Reginald Fessenden và Edwin Howard Armstrong |
| H12-cong_nghe_dien_dien_tu-b18-10 | 101 | Mục II.3 | Hình 18.10. Mạch giải điều chế biên độ |
| H12-cong_nghe_dien_dien_tu-b18-11 | 102 | Luyện tập | Hình 18.11. Biểu diễn dạng của một số tín hiệu |
| H12-cong_nghe_dien_dien_tu-b18-12 | 102 | Luyện tập | Hình 18.12. Tín hiệu điều chế biên độ |
