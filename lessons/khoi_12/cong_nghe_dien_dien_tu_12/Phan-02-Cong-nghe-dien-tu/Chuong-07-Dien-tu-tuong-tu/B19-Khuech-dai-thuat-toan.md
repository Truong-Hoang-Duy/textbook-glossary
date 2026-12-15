---
unit: cong_nghe_dien_dien_tu_12
lesson_id: b19
toc_path:
  - "Phần hai. Công nghệ điện tử"
  - "Chương VII. Điện tử tương tự"
  - "Bài 19. Khuếch đại thuật toán"
source_file: "SGK Cong nghe 12 Cong nghe dien dien tu - KNTT.pdf"
pdf_pages: [103, 108]
lesson_type: ly_thuyet
status: verified
---

<!-- pdf:103 -->

# BÀI 19: KHUẾCH ĐẠI THUẬT TOÁN

## 🎯 Sau khi học xong bài này, em sẽ:

Trình bày được kí hiệu, nguyên lí làm việc và ứng dụng cơ bản của khuếch đại thuật toán.

## 🔴 Mở đầu

![Hình 19.1](img/H12-cong_nghe_dien_dien_tu-b19-01.png)

Hình 19.1

Quan sát Hình 19.1 và cho biết trong mạch có các linh kiện điện tử nào?

## I – GIỚI THIỆU CHUNG

### 1. Khái niệm

**Khuếch đại thuật toán** là mạch tích hợp có hai lối vào, một lối ra và hệ số khuếch đại lớn.

Khuếch đại thuật toán có kí hiệu như Hình 19.2a. Trong mạch nguyên lí thường sử dụng kí hiệu khuếch đại thuật toán rút gọn như Hình 19.2b.

![Hình 19.2](img/H12-cong_nghe_dien_dien_tu-b19-02.png)

Hình 19.2. Kí hiệu khuếch đại thuật toán (a) Kí hiệu đầy đủ: 1 – Lối vào đảo, 2 – Lối vào không đảo, 3 – Lối ra, 4 – Nguồn dương, 5 – Nguồn âm; b) Kí hiệu rút gọn)

<!-- pdf:104 -->

Một IC khuếch đại thuật toán có thể có một hoặc nhiều khuếch đại thuật toán. Hình 19.3 là ví dụ sơ đồ chân của IC khuếch đại thuật toán LM 741 và LM 324.

![Hình 19.3](img/H12-cong_nghe_dien_dien_tu-b19-03.png)

Hình 19.3. Sơ đồ chân của IC khuếch đại thuật toán (a) LM 741; b) LM 324)

### 2. Nguyên lí làm việc

<!-- term: Nguyên lí làm việc của khuếch đại thuật toán -->
Khuếch đại thuật toán thực hiện khuếch đại sự chênh lệch giữa điện áp lối vào đảo và không đảo, sau đó kết quả đưa tới lối ra.

Hệ số khuếch đại A của khuếch đại thuật toán lớn, có thể tới $10^6$.

Khuếch đại thuật toán ở Hình 19.4 có hai điện áp lối vào đảo $U_1$ và không đảo $U_2$. Khi đó, điện áp lối ra $U_3 = A(U_2 - U_1)$.

![Hình 19.4](img/H12-cong_nghe_dien_dien_tu-b19-04.png)

Hình 19.4. Nguyên lí làm việc của khuếch đại thuật toán

## II – ỨNG DỤNG CƠ BẢN CỦA KHUẾCH ĐẠI THUẬT TOÁN

Khuếch đại thuật toán được kết nối với các linh kiện điện tử khác để tạo nên nhiều mạch ứng dụng. Một số mạch ứng dụng cơ bản sau đây sử dụng khuếch đại thuật toán với hệ số khuếch đại A bằng vô cùng.

### 1. Khuếch đại đảo

<!-- term: Mạch khuếch đại đảo -->
Hình 19.5 là mạch khuếch đại đảo thực hiện khuếch đại biên độ tín hiệu lối vào đảo $U_{vào}$ như công thức (19.1). Hệ số khuếch đại của mạch phụ thuộc vào các điện trở $R_1$ và $R_2$. Mạch khuếch đại đảo có tín hiệu lối ra ngược pha so với tín hiệu lối vào như biểu diễn trên Hình 19.6.

$$U_{ra} = -\frac{R_2}{R_1}U_{vào} \qquad (19.1)$$
<!-- ocr-ok: công thức toán LaTeX -->

$$G = \frac{R_2}{R_1} \qquad (19.2)$$
<!-- ocr-ok: công thức toán LaTeX -->

Trong đó G là hệ số khuếch đại của mạch được xác định như công thức (19.2). Dấu trừ thể hiện sự ngược pha của tín hiệu lối ra so với tín hiệu lối vào.

<!-- pdf:105 -->

![Hình 19.5](img/H12-cong_nghe_dien_dien_tu-b19-05.png)

Hình 19.5. Sơ đồ mạch khuếch đại đảo

![Hình 19.6](img/H12-cong_nghe_dien_dien_tu-b19-06.png)

Hình 19.6. Dạng tín hiệu lối vào và lối ra của mạch khuếch đại đảo

### 2. Khuếch đại không đảo

<!-- term: Mạch khuếch đại không đảo -->
Ngược lại với khuếch đại đảo, mạch khuếch đại không đảo ở Hình 19.7 có tín hiệu lối vào $U_{vào}$ đưa tới chân không đảo và được khuếch đại như công thức (19.3). Mạch khuếch đại đảo có tín hiệu lối ra cùng pha với tín hiệu lối vào, như biểu diễn trên Hình 19.8.

$$U_{ra} = \left(1 + \frac{R_2}{R_1}\right)U_{vào} \qquad (19.3)$$
<!-- ocr-ok: công thức toán LaTeX -->

Trong đó G là hệ số khuếch đại của mạch được xác định như công thức (19.4).

$$G = 1 + \frac{R_2}{R_1} \qquad (19.4)$$
<!-- ocr-ok: công thức toán LaTeX -->

![Hình 19.7](img/H12-cong_nghe_dien_dien_tu-b19-07.png)

Hình 19.7. Sơ đồ mạch khuếch đại không đảo

![Hình 19.8](img/H12-cong_nghe_dien_dien_tu-b19-08.png)

Hình 19.8. Dạng tín hiệu lối vào và lối ra của mạch khuếch đại không đảo

<!-- pdf:106 -->

### 3. Cộng đảo

<!-- term: Mạch cộng đảo -->
Hình 19.9 là sơ đồ mạch cộng đảo hai tín hiệu $U_{vào1}$ và $U_{vào2}$ tại lối vào đảo với các trọng số khác nhau như công thức (19.5). Trong đó, trọng số của mỗi tín hiệu được xác định bởi tỉ số giữa điện trở $R_f$ với điện trở tương ứng $R_1$ và $R_2$.

$$U_{ra} = -\left(\frac{R_f}{R_1}U_{vào1} + \frac{R_f}{R_2}U_{vào2}\right) \qquad (19.5)$$
<!-- ocr-ok: công thức toán LaTeX -->

![Hình 19.9](img/H12-cong_nghe_dien_dien_tu-b19-09.png)

Hình 19.9. Sơ đồ mạch cộng đảo

### 4. Cộng không đảo

<!-- term: Mạch cộng không đảo -->
Hình 19.10 là sơ đồ mạch cộng không đảo hai tín hiệu $U_{vào1}$ và $U_{vào2}$ tại lối vào không đảo với trọng số được xác định bởi các điện trở của mạch như công thức (19.6). Trọng số của mỗi tín hiệu được xác định bởi các điện trở của mạch.

$$U_{ra} = \left(1 + \frac{R_f}{R_g}\right)\left(\frac{R_2}{R_1 + R_2}U_{vào1} + \frac{R_1}{R_1 + R_2}U_{vào2}\right) \qquad (19.6)$$
<!-- ocr-ok: công thức toán LaTeX -->

![Hình 19.10](img/H12-cong_nghe_dien_dien_tu-b19-10.png)

Hình 19.10. Sơ đồ mạch cộng không đảo

### 5. Trừ

<!-- term: Mạch trừ -->
Hình 19.11 là sơ đồ mạch trừ hai tín hiệu $U_{vào1}$ và $U_{vào2}$ tại lối vào đảo và không đảo với trọng số. Trường hợp tín hiệu vào không đảo trừ tín hiệu vào đảo được xác định bởi các điện trở của mạch như công thức (19.7).

$$U_{ra} = \left(\frac{R_4}{R_3 + R_4}\right)\left(1 + \frac{R_2}{R_1}\right)U_{vào2} - \frac{R_2}{R_1}U_{vào1} \qquad (19.7)$$
<!-- ocr-ok: công thức toán LaTeX -->

![Hình 19.11](img/H12-cong_nghe_dien_dien_tu-b19-11.png)

Hình 19.11. Sơ đồ mạch trừ

### 6. So sánh

<!-- term: Mạch so sánh -->
Hình 19.12 là sơ đồ mạch so sánh hai điện áp lối vào. Điện áp lối vào không đảo lớn hơn điện áp lối vào đảo thì điện áp lối ra xấp xỉ bằng nguồn dương và ngược lại điện áp lối ra xấp xỉ nguồn âm.

Hình 19.12a là mạch so sánh đảo với điện áp $U_{vào}$ tại lối vào đảo được so sánh với điện áp ngưỡng $U_{ngưỡng}$ tại lối vào không đảo theo công thức (19.8).

$$\begin{cases} U_{vào} > U_{ngưỡng} \text{ thì } U_{ra} \approx -U_{cc} \\ U_{vào} < U_{ngưỡng} \text{ thì } U_{ra} \approx U_{cc} \end{cases} \qquad (19.8)$$
<!-- ocr-ok: công thức toán LaTeX -->

Hình 19.12b là mạch so sánh không đảo với $U_{vào}$ tại lối vào không đảo và $U_{ngưỡng}$ tại lối vào đảo theo công thức (19.9).

$$\begin{cases} U_{vào} > U_{ngưỡng} \text{ thì } U_{ra} \approx U_{cc} \\ U_{vào} < U_{ngưỡng} \text{ thì } U_{ra} \approx -U_{cc} \end{cases} \qquad (19.9)$$
<!-- ocr-ok: công thức toán LaTeX -->

<!-- pdf:107 -->

![Hình 19.12](img/H12-cong_nghe_dien_dien_tu-b19-12.png)

Hình 19.12. Mạch so sánh (a) Đảo; b) Không đảo)

## ✏️ Luyện tập

1. Mạch khuếch đại đảo ở Hình 19.13 có $R_1 = 1\text{ k}\Omega$, $R_2 = 10\text{ k}\Omega$.
   a) Xác định hệ số khuếch đại của mạch.
   b) Vẽ tín hiệu lối ra nếu tín hiệu lối vào là điện áp hình sin, biên độ 100 mV, tần số 1 Hz.

![Hình 19.13](img/H12-cong_nghe_dien_dien_tu-b19-13.png)

Hình 19.13. Mạch khuếch đại đảo

2. Mạch trừ ở Hình 19.14 có $R_1 = R_3 = 2\text{ k}\Omega$, $R_2 = R_4 = 10\text{ k}\Omega$. Tính điện áp $U_{ra}$ nếu $U_{vào1} = 1\text{ V}$, $U_{vào2} = 5\text{ V}$.

![Hình 19.14](img/H12-cong_nghe_dien_dien_tu-b19-14.png)

Hình 19.14. Mạch trừ

3. Mạch cộng không đảo ở Hình 19.15 có $R_1 = R_2 = 1\text{ k}\Omega$, $R_f = R_g = 10\text{ k}\Omega$. Tính điện áp $U_{ra}$ nếu $U_{vào1} = 1\text{ V}$, $U_{vào2} = 5\text{ V}$.

![Hình 19.15](img/H12-cong_nghe_dien_dien_tu-b19-15.png)

Hình 19.15. Mạch cộng không đảo

<!-- pdf:108 -->

4. Một mạch cộng đảo ở Hình 19.16 có $R_f = 3\text{ k}\Omega$, $R_1 = 1\text{ k}\Omega$, $R_2 = 1,5\text{ k}\Omega$. Tính điện áp $U_{ra}$ trong Bảng 19.1.

![Hình 19.16](img/H12-cong_nghe_dien_dien_tu-b19-16.png)

Hình 19.16. Mạch cộng đảo

Bảng 19.1.

| $U_{vào1}$ (V) | $U_{vào2}$ (V) | $U_{ra}$ (V) |
|---|---|---|
| 1 | 1 | ? |
| 2 | 1 | ? |
| 1,5 | 2 | ? |
| 1 | 1,5 | ? |

5. Một mạch so sánh đảo ở Hình 19.17 có $U_{cc} = 12\text{ V}$, $-U_{cc} = -12\text{ V}$. Tính điện áp $U_{ra}$ trong Bảng 19.2.

![Hình 19.17](img/H12-cong_nghe_dien_dien_tu-b19-17.png)

Hình 19.17. Mạch so sánh đảo

Bảng 19.2.

| $U_{vào}$ (V) | $U_{ngưỡng}$ (V) | $U_{ra}$ (V) |
|---|---|---|
| 1 | 0,5 | ? |
| 3 | –3 | ? |
| –5 | 0 | ? |
| 2,5 | 3 | ? |

## 🚀 Vận dụng

Sử dụng các nguồn tài liệu để tìm thêm ứng dụng của khuếch đại thuật toán trong thực tế.

## 📷 Danh sách hình trong bài

| Mã hình | Trang PDF | Vị trí | Chú thích |
|---|---|---|---|
| H12-cong_nghe_dien_dien_tu-b19-01 | 103 | Mở đầu | Hình 19.1 |
| H12-cong_nghe_dien_dien_tu-b19-02 | 103 | Mục I.1 | Hình 19.2. Kí hiệu khuếch đại thuật toán |
| H12-cong_nghe_dien_dien_tu-b19-03 | 104 | Mục I.1 | Hình 19.3. Sơ đồ chân của IC khuếch đại thuật toán |
| H12-cong_nghe_dien_dien_tu-b19-04 | 104 | Mục I.2 | Hình 19.4. Nguyên lí làm việc của khuếch đại thuật toán |
| H12-cong_nghe_dien_dien_tu-b19-05 | 105 | Mục II.1 | Hình 19.5. Sơ đồ mạch khuếch đại đảo |
| H12-cong_nghe_dien_dien_tu-b19-06 | 105 | Mục II.1 | Hình 19.6. Dạng tín hiệu lối vào và lối ra của mạch khuếch đại đảo |
| H12-cong_nghe_dien_dien_tu-b19-07 | 105 | Mục II.2 | Hình 19.7. Sơ đồ mạch khuếch đại không đảo |
| H12-cong_nghe_dien_dien_tu-b19-08 | 105 | Mục II.2 | Hình 19.8. Dạng tín hiệu lối vào và lối ra của mạch khuếch đại không đảo |
| H12-cong_nghe_dien_dien_tu-b19-09 | 106 | Mục II.3 | Hình 19.9. Sơ đồ mạch cộng đảo |
| H12-cong_nghe_dien_dien_tu-b19-10 | 106 | Mục II.4 | Hình 19.10. Sơ đồ mạch cộng không đảo |
| H12-cong_nghe_dien_dien_tu-b19-11 | 106 | Mục II.5 | Hình 19.11. Sơ đồ mạch trừ |
| H12-cong_nghe_dien_dien_tu-b19-12 | 107 | Mục II.6 | Hình 19.12. Mạch so sánh |
| H12-cong_nghe_dien_dien_tu-b19-13 | 107 | Luyện tập | Hình 19.13. Mạch khuếch đại đảo |
| H12-cong_nghe_dien_dien_tu-b19-14 | 107 | Luyện tập | Hình 19.14. Mạch trừ |
| H12-cong_nghe_dien_dien_tu-b19-15 | 107 | Luyện tập | Hình 19.15. Mạch cộng không đảo |
| H12-cong_nghe_dien_dien_tu-b19-16 | 108 | Luyện tập | Hình 19.16. Mạch cộng đảo |
| H12-cong_nghe_dien_dien_tu-b19-17 | 108 | Luyện tập | Hình 19.17. Mạch so sánh đảo |
