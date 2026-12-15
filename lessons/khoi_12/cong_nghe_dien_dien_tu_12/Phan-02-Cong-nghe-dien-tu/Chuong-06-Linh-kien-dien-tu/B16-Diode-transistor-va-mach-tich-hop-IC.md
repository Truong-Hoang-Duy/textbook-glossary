---
unit: cong_nghe_dien_dien_tu_12
lesson_id: b16
toc_path:
  - "Phần hai. Công nghệ điện tử"
  - "Chương VI. Linh kiện điện tử"
  - "Bài 16. Diode, transistor và mạch tích hợp IC"
source_file: "SGK Cong nghe 12 Cong nghe dien dien tu - KNTT.pdf"
pdf_pages: [86, 92]
lesson_type: ly_thuyet
status: verified
---

<!-- pdf:86 -->

# BÀI 16: DIODE, TRANSISTOR VÀ MẠCH TÍCH HỢP IC

## 🎯 Sau khi học xong bài này, em sẽ:

- Vẽ được kí hiệu, trình bày được công dụng và thông số kĩ thuật của linh kiện bán dẫn diode, transistor và IC.
- Nhận biết, đọc số liệu kĩ thuật, lựa chọn, kiểm tra được linh kiện bán dẫn diode, transistor và IC.

## 🔴 Mở đầu

![Hình 16.1](img/H12-cong_nghe_dien_dien_tu-b16-01.png)

Hình 16.1

Trong mạch lắp ráp Hình 16.1 có các linh kiện: điện trở, tụ điện, diode, transistor và IC. Hãy cho biết linh kiện nào là diode, transistor và IC?

## I – DIODE

## ❓ Khám phá

Quan sát Hình 16.2 và cho biết hoạt động, công dụng của diode.

![Hình 16.2](img/H12-cong_nghe_dien_dien_tu-b16-02.png)

Hình 16.2. Hoạt động của diode khi có đầu vào là điện áp xoay chiều

<!-- pdf:87 -->

### 1. Công dụng

Diode có công dụng cho dòng điện đi qua theo một chiều nhất định. Do vậy, diode thường được sử dụng để biến đổi dòng điện xoay chiều thành dòng điện một chiều. Ngoài ra diode còn sử dụng để ổn áp,...

### 2. Hình dạng và kí hiệu

**Diode** là một linh kiện được tạo thành từ hai lớp vật liệu bán dẫn P, N. Lớp bán dẫn P mang điện tích dương được nối với cực anode (A), lớp bán dẫn N mang điện tích âm được nối với cực cathode (K) như trên Hình 16.3.

Khi được phân cực thuận ($U_{AK} > 0$) thì diode dẫn, cho dòng điện đi theo chiều thuận từ A đến K. Diode dẫn hoàn toàn khi $U_{AK} > U_F$ ($U_F$ là điện áp ngưỡng. Với diode Si, $U_F$ có giá trị trong khoảng từ 0,6 V đến 0,8 V). Ngược lại, khi được phân cực ngược ($U_{AK} < 0$) thì diode không cho dòng điện đi qua.

![Hình 16.3](img/H12-cong_nghe_dien_dien_tu-b16-03.png)

Hình 16.3. Cấu tạo của diode

Hình dạng một số loại diode và kí hiệu tương ứng được chỉ ra trên Bảng 16.1.

![Bảng 16.1](img/H12-cong_nghe_dien_dien_tu-b16-04.png)

Bảng 16.1. Hình dạng và kí hiệu của một số loại diode cơ bản

| Tên gọi | Hình dạng | Kí hiệu |
|---|---|---|
| Diode thường (Diode chỉnh lưu) | (Xem hình) | (Xem hình) |
| Diode ổn áp | (Xem hình) | (Xem hình) |
<!-- ocr-ok: bảng chứa ảnh và kí hiệu mạch điện (đã cắt hình riêng) -->

### 3. Thông số kĩ thuật

- **Dòng định mức** ($I_{đm}$): Là trị số dòng điện lớn nhất cho phép chạy qua diode mà vẫn đảm bảo an toàn.
- **Điện áp ngược lớn nhất** ($U_{nMax}$): Là trị số điện áp lớn nhất cho phép đặt lên hai cực của diode mà vẫn đảm bảo an toàn, diode không bị đánh thủng.

Diode có nhiều loại với các số liệu kĩ thuật khác nhau. Để đọc và hiểu được các số liệu kĩ thuật này, ta cần tra cứu theo bảng dữ liệu (datasheet) cung cấp bởi nhà sản xuất.

## ✏️ Luyện tập

Đọc và cho biết ý nghĩa của các thông số kĩ thuật tương ứng với ba diode trong Bảng 16.2.

Bảng 16.2. Thông số kĩ thuật của diode

| Thứ tự | Kí hiệu diode | $U_{nMax}$ (V) | $I_{đm}$ (A) |
|---|---|---|---|
| 1 | 1N5400 | 50 | 3 |
| 2 | 1N5402 | 200 | 3 |
| 3 | 1N4002G | 100 | 1 |

<!-- pdf:88 -->

## II – TRANSISTOR LƯỠNG CỰC

## ❓ Khám phá

Hình 16.4 minh hoạ nhóm các linh kiện điện tử gồm: điện trở, tụ điện, diode và transistor. Hãy cho biết transistor có đặc điểm nhận dạng gì khác so với các linh kiện còn lại?

![Hình 16.4](img/H12-cong_nghe_dien_dien_tu-b16-05.png)

Hình 16.4. Linh kiện điện tử

### 1. Công dụng

Transistor lưỡng cực thường được sử dụng để thực hiện các chức năng như khuếch đại tín hiệu, chuyển mạch điện tử với hai trạng thái đóng và mở (ON/OFF).

### 2. Hình dạng và kí hiệu

**Transistor lưỡng cực** có cấu tạo gồm ba lớp vật liệu bán dẫn tương ứng với đầu ra là ba cực: Base (B), Collector (C) và Emitter (E). Có hai loại transistor lưỡng cực là NPN và PNP. Cấu tạo và kí hiệu của hai loại transistor này như Bảng 16.3.

![Bảng 16.3](img/H12-cong_nghe_dien_dien_tu-b16-06.png)

Bảng 16.3. Cấu tạo và kí hiệu transistor lưỡng cực

| Tên gọi | Cấu tạo | Kí hiệu |
|---|---|---|
| Transistor NPN | (Xem hình) | (Xem hình) |
| Transistor PNP | (Xem hình) | (Xem hình) |
<!-- ocr-ok: bảng chứa sơ đồ cấu tạo và kí hiệu mạch điện (đã cắt hình riêng) -->

Hoạt động của transistor lưỡng cực phụ thuộc vào trạng thái phân cực của lớp tiếp giáp (B-E) giữa cực B và E, lớp tiếp giáp (B-C) giữa cực B và C. Cụ thể, transistor loại NPN dẫn dòng khi $U_{BE} > U_F$ và $U_{CE} > 0$; transistor loại PNP dẫn dòng khi $U_{BE} < -U_F$ và $U_{CE} < 0$, trong đó: $U_F$ là điện áp ngưỡng. Tuỳ theo vật liệu chế tạo transistor, $U_F$ có giá trị từ 0,3 V đến 0,7 V.

Hình dạng một số loại transistor lưỡng cực như Hình 16.5.

![Hình 16.5](img/H12-cong_nghe_dien_dien_tu-b16-07.png)

Hình 16.5. Hình dạng một số loại transistor lưỡng cực

<!-- pdf:89 -->

### 3. Thông số kĩ thuật

- **Điện áp định mức collector – emitter** ($U_{CEO}$): Là điện áp lớn nhất cho phép đặt lên hai cực C và E để transistor có thể làm việc mà không bị đánh hỏng.
- **Điện áp định mức base – emitter** ($U_{BEO}$): Là điện áp lớn nhất cho phép đặt vào hai cực B và E để transistor có thể làm việc mà không bị đánh hỏng.
- **Dòng điện collector định mức** ($I_C$): Là dòng điện collector lớn nhất cho phép chạy qua transistor.
- **Dòng điện base định mức** ($I_B$): Là dòng điện base lớn nhất cho phép chạy qua transistor.
- **Hệ số khuếch đại dòng** ($\beta$): Là tỉ số giữa dòng điện $I_C$ và $I_B$ của transistor.

Trên thực tế, transistor do Nhật Bản sản xuất được sử dụng rộng rãi. Kí hiệu tên của transistor này thường có dạng: Axxxx, Bxxxx, Cxxxx và Dxxxx. Ví dụ: A564, B733, C828, D1555. Trong đó, “A” và “B” là kí hiệu dùng cho transistor PNP, “C” và “D” là kí hiệu dùng cho transistor NPN.

## ✏️ Luyện tập

Trên thân của ba linh kiện transistor khác nhau ghi các kí hiệu: C945, A1015, C1815. Em hãy cho biết tên của nước sản xuất và phân loại (NPN hay PNP) các transistor này.

## III – MẠCH TÍCH HỢP IC

## ❓ Khám phá

Quan sát Hình 16.6 và cho biết nhận xét của em về đặc điểm hình dạng và cách bố trí các chân (pin) của IC 74LS32.

![Hình 16.6](img/H12-cong_nghe_dien_dien_tu-b16-08.png)

Hình 16.6. IC 74LS32 và sơ đồ chân tương ứng

### 1. Công dụng

**IC** là tên viết tắt tiếng Anh của thuật ngữ mạch tích hợp (Integrated Circuit). IC được chế tạo bằng các công nghệ đặc biệt với độ chính xác cao, trong đó tích hợp một lượng lớn các linh kiện điện tử siêu nhỏ.

IC có nhiều công dụng và được ứng dụng rộng rãi trong hầu hết các thiết bị điện tử của đời sống. Trong mạch điện tử, IC có thể thực hiện các chức năng như: khuếch đại, tạo dao động, bộ nhớ máy tính, vi xử lí,... IC với các đặc điểm: kích thước nhỏ gọn, hiệu năng xử lí cao, giá thành rẻ đã góp phần quan trọng nhằm làm giảm kích thước và giá thành đồng thời cũng làm tăng hiệu năng và độ chính xác trong xử lí của các thiết bị điện tử.

<!-- pdf:90 -->

### 2. Nhận biết và phân loại

Mỗi IC có kí hiệu và các chân (pin) khác nhau. Khi sử dụng IC cần tra cứu sổ tay và các tài liệu kĩ thuật đi kèm tương ứng để hiểu rõ về đặc điểm của từng chân IC, chức năng và thông số kĩ thuật chung của mỗi IC. Thông thường, các chân của IC được bố trí theo kiểu hình răng lược có một hàng chân hoặc kiểu chân rết có hai hàng chân. Cách đếm chân IC theo quy ước như Hình 16.7.

![Hình 16.7](img/H12-cong_nghe_dien_dien_tu-b16-09.png)

Hình 16.7. Cách bố trí các chân của IC (a) IC có một hàng chân; b) IC có hai hàng chân)

Đối với IC có một hàng chân: nhìn theo mặt bên phải, tức là mặt có ghi các chữ số kí hiệu của IC, ta đếm từ số 1 đến số cuối theo chiều từ trái sang phải.

Đối với IC có hai hàng chân: nhìn từ trên xuống, đếm từ số 1 đến số cuối theo chiều ngược kim đồng hồ, bắt đầu từ bên có đánh dấu trên thân của IC.

Hình dạng của một số loại IC được đưa ra trên Hình 16.8.

![Hình 16.8](img/H12-cong_nghe_dien_dien_tu-b16-10.png)

Hình 16.8. Hình dạng của một số loại IC

IC có thể được phân loại dựa trên nhiều tiêu chí khác nhau. Ở đây, ta phân loại IC theo ba tiêu chí cơ bản như sau:

*Phân loại dựa theo mật độ tích hợp:*

- **SSI**: Mật độ tích hợp nhỏ, chỉ loại IC chứa vài chục transistor.
- **MSI**: Mật độ tích hợp trung bình, chỉ loại IC chứa vài trăm transistor.
- **LSI**: Mật độ tích hợp lớn, chỉ loại IC chứa hàng nghìn transistor.
- **VLSI**: Mật độ tích hợp rất lớn, chỉ loại IC có hàng trăm ngàn đến vài tỉ transistor.

<!-- pdf:91 -->

*Phân loại theo đặc điểm tín hiệu xử lí:*

- **IC tương tự**: Làm việc với tín hiệu tương tự, điển hình là các IC tuyến tính, IC công suất và IC cao tần.
- **IC số**: Làm việc với tín hiệu số. IC số được thiết kế với phần tử cơ bản là cổng logic, mạch logic tổ hợp.
- **IC kết hợp tương tự và số**: IC này gồm các khối có khả năng xử lí và làm việc với cả tín hiệu tương tự và tín hiệu số.

*Phân loại theo công dụng:*

- IC sử dụng trong các bộ xử lí trung tâm (CPU), bộ vi xử lí, vi điều khiển và bộ nhớ máy tính.
- IC sử dụng trong các thiết bị cảm biến như: cảm biến nhiệt, cảm biến ánh sáng, cảm biến áp suất,...
- IC dùng trong các mạch xử lí dòng điện và điện áp lớn (IC công suất).

## IV – THỰC HÀNH

### 1. Chuẩn bị vật tư, dụng cụ (cho một nhóm học sinh)

- Đồng hồ vạn năng: 1 chiếc.
- Diode SR5100: 3 chiếc.
- Transistor C1815: 3 chiếc.
- IC 74LS32: 2 chiếc.
- IC 74HC08N: 2 chiếc.

### 2. Đo và kiểm tra linh kiện

**a) Đo và kiểm tra diode**

Để kiểm tra diode còn hoạt động tốt hay không, ta sử dụng đồng hồ vạn năng và làm theo các bước sau:

- *Bước 1:* Chuyển đồng hồ vạn năng về chế độ đo diode.
- *Bước 2:* Chạm que đen của đồng hồ vào cực cathode (K), que đỏ vào cực anode (A) (Hình 16.9).

![Hình 16.9](img/H12-cong_nghe_dien_dien_tu-b16-11.png)

Hình 16.9. Kiểm tra diode

- *Bước 3:* Quan sát giá trị hiển thị trên đồng hồ vạn năng: Nếu giá trị nằm trong dải điện áp từ 0,3 V đến 0,8 V thì có nghĩa diode hoạt động tốt. Ngược lại, nếu giá trị là 0 V hoặc hiển thị bởi kí tự đặc biệt “OL” (tương ứng với mức trở kháng cao) thì có nghĩa diode đã bị hỏng.

<!-- pdf:92 -->

**b) Đo và kiểm tra transistor**

Ta có thể kiểm tra transistor còn hoạt động tốt hay không bằng cách sử dụng đồng hồ vạn năng và thực hiện theo các bước sau:

- *Bước 1:* Chuyển đồng hồ vạn năng về chế độ đo diode.
- *Bước 2:* Sử dụng tài liệu tra cứu (datasheet) cung cấp bởi nhà sản xuất để xác định rõ vị trí các chân B, C, E của transistor và loại transistor (NPN hay PNP).
- *Bước 3:* Nếu transistor loại NPN thì chạm que đỏ của đồng hồ vào chân B, que đen vào chân E. Sau đó, giữ nguyên vị trí que đỏ, chuyển vị trí que đen từ chân E sang chân C (Hình 16.10).

![Hình 16.10](img/H12-cong_nghe_dien_dien_tu-b16-12.png)

Hình 16.10. Kiểm tra transistor

- *Bước 4:* Quan sát giá trị hiển thị trên đồng hồ vạn năng: Trong cả hai trường hợp khi que đen đặt vào chân E và chân C, nếu giá trị hiển thị nằm trong dải điện áp từ 0,3 V đến 0,8 V thì có nghĩa transistor hoạt động tốt. Ngược lại, nếu giá trị là 0 V hoặc hiển thị bởi kí tự đặc biệt “OL” thì có nghĩa transistor đã bị hỏng.

**c) Đo và kiểm tra IC**

Trên thực tế, IC có nhiều chủng loại phong phú với thông số đặc trưng khác nhau. Để kiểm tra và xác định rõ được các chức năng và hoạt động của mỗi loại IC, cần sử dụng tài liệu tra cứu (datasheet) cung cấp bởi nhà sản xuất. Trong trường hợp đơn giản, ta có thể sử dụng đồng hồ vạn năng để kiểm tra IC còn tốt hay không thông qua đo kiểm tra trạng thái ngắn mạch hay chập mạch của IC. Các bước thực hiện như sau:

- *Bước 1:* Chuyển đồng hồ vạn năng về chế độ đo thông mạch (Hình 16.11).
- *Bước 2:* Chạm lần lượt que đỏ và que đen của đồng hồ vào các chân (PIN) nằm trên mỗi cạnh của IC.
- *Bước 3:* Nếu thấy đồng hồ phát ra tiếng “bíp” thì đó là dấu hiệu cho thấy IC bị ngắn mạch, cần thay thế vì IC có thể đã bị hỏng.

![Hình 16.11](img/H12-cong_nghe_dien_dien_tu-b16-13.png)

Hình 16.11. Kiểm tra IC

## 📷 Danh sách hình trong bài

| Mã hình | Trang PDF | Vị trí | Chú thích |
|---|---|---|---|
| H12-cong_nghe_dien_dien_tu-b16-01 | 86 | Mở đầu | Hình 16.1 |
| H12-cong_nghe_dien_dien_tu-b16-02 | 86 | Mục I / Khám phá | Hình 16.2. Hoạt động của diode khi có đầu vào là điện áp xoay chiều |
| H12-cong_nghe_dien_dien_tu-b16-03 | 87 | Mục I.2 | Hình 16.3. Cấu tạo của diode |
| H12-cong_nghe_dien_dien_tu-b16-04 | 87 | Mục I.2 | Bảng 16.1. Hình dạng và kí hiệu của một số loại diode cơ bản |
| H12-cong_nghe_dien_dien_tu-b16-05 | 88 | Mục II / Khám phá | Hình 16.4. Linh kiện điện tử |
| H12-cong_nghe_dien_dien_tu-b16-06 | 88 | Mục II.2 | Bảng 16.3. Cấu tạo và kí hiệu transistor lưỡng cực |
| H12-cong_nghe_dien_dien_tu-b16-07 | 88 | Mục II.2 | Hình 16.5. Hình dạng một số loại transistor lưỡng cực |
| H12-cong_nghe_dien_dien_tu-b16-08 | 89 | Mục III / Khám phá | Hình 16.6. IC 74LS32 và sơ đồ chân tương ứng |
| H12-cong_nghe_dien_dien_tu-b16-09 | 90 | Mục III.2 | Hình 16.7. Cách bố trí các chân của IC |
| H12-cong_nghe_dien_dien_tu-b16-10 | 90 | Mục III.2 | Hình 16.8. Hình dạng của một số loại IC |
| H12-cong_nghe_dien_dien_tu-b16-11 | 91 | Mục IV.2a | Hình 16.9. Kiểm tra diode |
| H12-cong_nghe_dien_dien_tu-b16-12 | 92 | Mục IV.2b | Hình 16.10. Kiểm tra transistor |
| H12-cong_nghe_dien_dien_tu-b16-13 | 92 | Mục IV.2c | Hình 16.11. Kiểm tra IC |
