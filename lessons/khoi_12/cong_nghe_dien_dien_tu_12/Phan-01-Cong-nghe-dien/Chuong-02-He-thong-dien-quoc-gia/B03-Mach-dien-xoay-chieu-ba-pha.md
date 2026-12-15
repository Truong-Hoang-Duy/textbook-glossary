---
unit: cong_nghe_dien_dien_tu_12
lesson_id: b03
toc_path:
  - "Phần một. Công nghệ điện"
  - "Chương II. Hệ thống điện quốc gia"
  - "Bài 3. Mạch điện xoay chiều ba pha"
source_file: "SGK Cong nghe 12 Cong nghe dien dien tu - KNTT.pdf"
pdf_pages: [19, 23]
lesson_type: ly_thuyet
status: verified
---

<!-- pdf:19 -->

# BÀI 3: MẠCH ĐIỆN XOAY CHIỀU BA PHA

## 🎯 Sau khi học xong bài này, em sẽ:

- Trình bày được khái niệm và nguyên lí tạo ra dòng điện xoay chiều ba pha.
- Mô tả được cách nối nguồn, tải ba pha.
- Xác định các thông số hiệu dụng của mạch điện ba pha đối xứng.

## 🔴 Mở đầu

![Hình 3.1](img/H12-cong_nghe_dien_dien_tu-b03-01.png)

Hình 3.1

Hãy kể tên và cho biết đặc điểm của thiết bị điện có trong Hình 3.1.
<!-- ocr-ok: OCR đọc sai chữ in nghiêng ở mục Mở đầu -->

## I – DÒNG ĐIỆN XOAY CHIỀU BA PHA

## ❓ Khám phá

Em hãy cho biết:

- Trong Hình 3.2, sơ đồ nào mô tả cấu tạo máy phát điện một pha và ba pha?
- Trong Hình 3.3, đồ thị nào biểu diễn sức điện động tức thời một pha và ba pha?
- Khác biệt chính giữa máy phát điện một pha và ba pha là gì?

![Hình 3.2](img/H12-cong_nghe_dien_dien_tu-b03-02.png)

Hình 3.2. Sơ đồ máy phát điện một pha và ba pha

<!-- pdf:20 -->

![Hình 3.3](img/H12-cong_nghe_dien_dien_tu-b03-03.png)

Hình 3.3. Đồ thị biểu diễn sức điện động tức thời một pha và ba pha

### 1. Dòng điện xoay chiều một pha

**Dòng điện xoay chiều một pha** là dòng điện biến thiên tuần hoàn theo dạng hình sin, được minh hoạ như đồ thị Hình 3.4 và có biểu thức như sau:

$$i = I_m \sin(\omega t + \psi)$$
<!-- ocr-ok: công thức LaTeX khớp nguyên văn ảnh trang 20 -->

Với $I_m$ là giá trị dòng điện cực đại (biên độ), đơn vị là ampe (A).

$\omega$ là tốc độ góc của dòng điện, đơn vị rad/s.

$\psi$ là góc pha ban đầu, đơn vị là rad.

$I = \dfrac{I_m}{\sqrt{2}}$ là giá trị dòng điện hiệu dụng, đơn vị là ampe (A).

$T = \dfrac{2\pi}{\omega}$ là chu kì của dòng điện, đơn vị là giây (s).

$f = \dfrac{1}{T}$ là tần số của dòng điện, đơn vị là héc (Hz).

![Hình 3.4](img/H12-cong_nghe_dien_dien_tu-b03-04.png)

Hình 3.4. Đồ thị trị số tức thời của dòng điện một pha

<!-- term: Tổng trở -->
Tổng trở được kí hiệu là $Z_t$. Tổng trở $Z_t$ đặc trưng bởi độ lớn $z_t$ và góc pha $\varphi$, với $z_t = \sqrt{R^2 + X^2}$ và $\tan\varphi = \dfrac{X}{R}$.

Trong đó: $R$ là điện trở của tải điện ($\Omega$), $X$ là điện kháng của tải điện ($\Omega$).

$$X = X_L - X_C$$
<!-- ocr-ok: công thức LaTeX khớp nguyên văn ảnh trang 20 -->

$$X_L = \omega L = 2\pi f L$$
<!-- ocr-ok: công thức LaTeX khớp nguyên văn ảnh trang 20 -->

$$X_C = \dfrac{1}{\omega C} = \dfrac{1}{2\pi f C}.$$
<!-- ocr-ok: công thức LaTeX khớp nguyên văn ảnh trang 20 -->

### 2. Dòng điện xoay chiều ba pha

**a) Khái niệm**

<!-- term: Dòng điện xoay chiều ba pha -->
Dòng điện xoay chiều ba pha được tạo ra trong mạch điện ba pha. Mạch ba pha gồm nguồn điện ba pha, đường dây truyền tải ba pha và tải điện ba pha.

Dòng điện xoay chiều ba pha được sử dụng rộng rãi trong sản xuất và đời sống.

**b) Nguyên lí tạo ra dòng điện xoay chiều ba pha**

Để tạo ra dòng điện xoay chiều ba pha, người ta sử dụng nguồn điện xoay chiều ba pha được tạo ra từ máy phát điện ba pha có sơ đồ cấu tạo như Hình 3.2a.

<!-- pdf:21 -->

- **Phần tĩnh (stator)** là lõi thép có rãnh, đặt 3 cuộn dây AX, BY, CZ có cùng số vòng và kích thước dây, lệch nhau góc 120°. Mỗi cuộn dây được gọi là một pha: cuộn dây AX, BY, CZ tương ứng với pha A, B, C của máy phát điện.
- **Phần quay (rotor)** là một nam châm điện. Khi nam châm quay với tốc độ góc $\omega$ không đổi, trong cuộn dây mỗi pha xuất hiện sức điện động xoay chiều một pha. Do các cuộn dây có cùng thông số và đặt lệch nhau một góc 120°, nên sức điện động trên các pha A, B, C là $e_A, e_B, e_C$ bằng nhau về biên độ và tần số nhưng pha lệch nhau một góc $\dfrac{2\pi}{3}$ rad như Hình 3.3b.

## II – CÁCH NỐI NGUỒN VÀ TẢI BA PHA

Tải (thiết bị tiêu thụ điện năng) trên mỗi pha A, B, C của nguồn điện ba pha có tổng trở được kí hiệu là $Z_A, Z_B, Z_C$. Thông thường, có hai cách nối nguồn và tải ba pha như sau:

- **Nối hình sao (Y)**: Ba điểm cuối X, Y, Z của các pha được nối với nhau tạo thành điểm trung tính O.
- **Nối hình tam giác ($\Delta$)**: Điểm đầu của pha này được nối với điểm cuối của pha kia tạo thành hình tam giác.

### 1. Cách nối nguồn điện ba pha

Nguồn điện ba pha được nối theo hình sao hoặc hình tam giác như minh hoạ trong Hình 3.5, hình thành nguồn điện ba pha ba dây (Hình 3.5a và 3.5c) hoặc nguồn điện ba pha bốn dây (Hình 3.5b).

![Hình 3.5](img/H12-cong_nghe_dien_dien_tu-b03-05.png)

Hình 3.5. Cách nối nguồn ba pha

### 2. Cách nối tải ba pha

Tải ba pha được nối theo hình sao hoặc tam giác như minh hoạ trong Hình 3.6.

![Hình 3.6](img/H12-cong_nghe_dien_dien_tu-b03-06.png)

Hình 3.6. Cách nối tải ba pha

<!-- pdf:22 -->

## III – MẠCH ĐIỆN BA PHA

Nguồn và tải ba pha được kết nối với nhau thông qua các đường dây ba pha tạo thành **mạch điện ba pha**, dẫn điện năng từ nguồn tới tải. Tuỳ theo cách nối, mạch điện ba pha có thể là mạch ba pha ba dây hoặc ba pha bốn dây.

### 1. Sơ đồ mạch điện ba pha

Mạch điện ba pha có sơ đồ thường gặp như trong Hình 3.7, trong đó:

- Dòng điện chạy trong dây pha gọi là **dòng điện dây**, kí hiệu là $I_d$.
- Dòng điện chạy trong mỗi pha gọi là **dòng điện pha**, kí hiệu là $I_p$.
- Điện áp giữa hai dây pha gọi là **điện áp dây**, kí hiệu là $U_d$.
- Điện áp trên giữa điểm đầu và điểm cuối mỗi pha hoặc giữa dây pha và dây trung tính gọi là **điện áp pha**, kí hiệu là $U_p$.

![Hình 3.7](img/H12-cong_nghe_dien_dien_tu-b03-07.png)

Hình 3.7. Sơ đồ một số mạch điện ba pha thường gặp

### 2. Mạch điện ba pha đối xứng

<!-- term: Mạch điện ba pha đối xứng -->
Mạch điện ba pha được gọi là đối xứng nếu có nguồn đối xứng và tải đối xứng.

- **Nguồn đối xứng** là nguồn có biên độ và tần số bằng nhau, pha lệch nhau $\dfrac{2\pi}{3}$ rad.
- Tải được gọi là **đối xứng** nếu $Z_A = Z_B = Z_C$.

Trong mạch điện ba pha đối xứng, các thông số hiệu dụng (dòng điện và điện áp) của dây và pha được xác định như sau:

- Trường hợp tải nối hình sao (Y) như Hình 3.7a, b:

$$I_d = I_p$$

$$U_d = \sqrt{3} U_p$$
<!-- ocr-ok: công thức LaTeX khớp nguyên văn ảnh trang 22 -->

<!-- pdf:23 -->

- Trường hợp tải nối hình tam giác ($\Delta$) như Hình 3.7c, d:

$$I_d = \sqrt{3} I_p$$
<!-- ocr-ok: công thức LaTeX khớp nguyên văn ảnh trang 23 -->

$$U_d = U_p$$

Ví dụ: Một tải ba pha gồm 3 điện trở $R = 50\ \Omega$ nối hình tam giác, nối vào nguồn điện ba pha có $U_d = 380\text{ V}$. Tính dòng điện pha và dòng điện dây.

Giải:

Vì tải nối hình tam giác nên ta có: $U_p = U_d = 380\text{ V}$.

Dòng điện pha của tải: $I_p = \dfrac{U_p}{R} = \dfrac{380}{50} = 7,6\text{ A}$.

Dòng điện dây: $I_d = \sqrt{3} I_p = \sqrt{3} \cdot 7,6 = 13,16\text{ A}$.

## ✏️ Luyện tập

1. Quan sát Hình 3.3b và viết biểu thức sức điện động tức thời $e_A, e_B, e_C$ trên các pha của máy phát điện ba pha.
2. Cho mạch điện ba pha tải đối xứng nối theo hình sao trong đó điện áp pha $U_p = 220\text{ V}$ và tải ba pha gồm 3 điện trở $R = 50\ \Omega$. Tính dòng điện pha, dòng điện dây và điện áp dây của mạch.
3. Quan sát Hình 3.8 và cho biết nguồn điện và các tải ba pha 1, 2, 3 được nối theo hình gì?

![Hình 3.8](img/H12-cong_nghe_dien_dien_tu-b03-08.png)

Hình 3.8. Tải ba pha được nối với nguồn theo các cách khác nhau

4. Cho nguồn điện xoay chiều ba pha, bốn dây có điện áp dây/pha là 380/220 V, 6 bóng đèn loại 60 W – 220 V và một máy bơm nước ba pha 2,2 kW – 380 V. Xác định cách nối các thiết bị với nguồn điện để chúng hoạt động bình thường trong mạch ba pha đối xứng và tính các thông số dây và pha của mạch điện.

## 🚀 Vận dụng

Mạng điện gia đình em dùng nguồn một pha hay ba pha? Trường hợp nào cần dùng nguồn ba pha?

## 📷 Danh sách hình trong bài

| Mã hình | Trang PDF | Vị trí | Chú thích |
|---|---|---|---|
| H12-cong_nghe_dien_dien_tu-b03-01 | 19 | Mở đầu | Hình 3.1 |
| H12-cong_nghe_dien_dien_tu-b03-02 | 19 | Mục I / Khám phá | Hình 3.2. Sơ đồ máy phát điện một pha và ba pha |
| H12-cong_nghe_dien_dien_tu-b03-03 | 20 | Mục I / Khám phá | Hình 3.3. Đồ thị biểu diễn sức điện động tức thời một pha và ba pha |
| H12-cong_nghe_dien_dien_tu-b03-04 | 20 | Mục I.1 | Hình 3.4. Đồ thị trị số tức thời của dòng điện một pha |
| H12-cong_nghe_dien_dien_tu-b03-05 | 21 | Mục II.1 | Hình 3.5. Cách nối nguồn ba pha |
| H12-cong_nghe_dien_dien_tu-b03-06 | 21 | Mục II.2 | Hình 3.6. Cách nối tải ba pha |
| H12-cong_nghe_dien_dien_tu-b03-07 | 22 | Mục III.1 | Hình 3.7. Sơ đồ một số mạch điện ba pha thường gặp |
| H12-cong_nghe_dien_dien_tu-b03-08 | 23 | Luyện tập | Hình 3.8. Tải ba pha được nối với nguồn theo các cách khác nhau |
