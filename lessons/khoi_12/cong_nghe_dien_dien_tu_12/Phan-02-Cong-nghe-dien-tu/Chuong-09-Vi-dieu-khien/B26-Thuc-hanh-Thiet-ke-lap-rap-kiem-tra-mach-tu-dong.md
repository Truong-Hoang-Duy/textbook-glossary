---
unit: cong_nghe_dien_dien_tu_12
lesson_id: b26
toc_path:
  - "Phần hai. Công nghệ điện tử"
  - "Chương IX. Vi điều khiển"
  - "Bài 26. Thực hành: Thiết kế, lắp ráp, kiểm tra mạch tự động điều chỉnh cường độ sáng của LED theo môi trường xung quanh"
source_file: "SGK Cong nghe 12 Cong nghe dien dien tu - KNTT.pdf"
pdf_pages: [141, 144]
lesson_type: thuc_hanh
status: verified
---

<!-- pdf:141 -->
# BÀI 26: THỰC HÀNH: THIẾT KẾ, LẮP RÁP, KIỂM TRA MẠCH TỰ ĐỘNG ĐIỀU CHỈNH CƯỜNG ĐỘ SÁNG CỦA LED THEO MÔI TRƯỜNG XUNG QUANH

## 🎯 Sau khi học xong bài này, em sẽ:

Thiết kế, lắp ráp, kiểm tra được mạch điện tử ứng dụng dùng bo mạch lập trình vi điều khiển.

## I – MỤC ĐÍCH, YÊU CẦU

### 1. Mục đích

Giúp học sinh nắm vững nguyên lí thiết kế cũng như làm quen với các hoạt động lắp ráp và kiểm tra mạch điện tử ứng dụng bo mạch lập trình vi điều khiển để tự động điều chỉnh cường độ sáng của LED thích nghi với môi trường xung quanh.

### 2. Yêu cầu

- Lắp ráp được mạch điện tử và lập trình được vi điều khiển để tự động tăng/giảm cường độ sáng của đèn tuỳ theo mức độ ánh sáng mạnh/yếu của môi trường.
- Kiểm tra được hoạt động của mạch điện thông qua đồng hồ vạn năng và môi trường lập trình tích hợp Arduino IDE.

### 3. Sơ đồ mạch điện

Sơ đồ mạch điện dùng trong bài thực hành này được cho trên Hình 26.1, trong đó giá trị điện áp qua điện trở quang R1 sẽ được đưa vào cổng tương tự A0 còn tín hiệu điều khiển LED D1 sẽ được xuất ra cổng số 9 của Arduino Uno. Mạch hoạt động dựa trên nguyên lí giá trị điện áp đưa vào cổng A0 tỉ lệ với cường độ sáng trên R1: khi bị chiếu sáng yếu, R1 tăng cao khiến cho điện áp vào cổng A0 thấp; ngược lại, khi bị chiếu sáng mạnh, R1 giảm đi làm cho điện áp vào cổng A0 tăng lên. Từ đó, ta có thể lập trình sao cho độ lớn của tín hiệu điều khiển xuất ra cổng số 9 tỉ lệ với giá trị đọc được trên cổng A0.

![Hình 26.1](img/H12-cong_nghe_dien_dien_tu-b26-01.png)

Hình 26.1. Sơ đồ mạch điều khiển

<!-- pdf:142 -->
## II – CHUẨN BỊ DỤNG CỤ VÀ VẬT LIỆU

- Máy tính cá nhân: 1 chiếc.
- Bo mạch Arduino Uno: 1 chiếc.
- Bo mạch thử: 1 chiếc.
- Điện trở quang: 1 chiếc.
- Điện trở 220 Ω: 1 chiếc.
- Điện trở 10 kΩ: 1 chiếc.
- LED: 1 chiếc.
- Dây nối: 1 m.

## III – NỘI DUNG VÀ QUY TRÌNH THỰC HÀNH

*Bước 1:* Lắp ráp linh kiện và kết nối bo mạch lập trình vi điều khiển với máy tính

**a)** Lắp ráp các linh kiện lên bo mạch thử theo sơ đồ nguyên lí ở Hình 26.1. Mạch điện sau khi lắp ráp hoàn chỉnh có dạng như Hình 26.2.

![Hình 26.2](img/H12-cong_nghe_dien_dien_tu-b26-02.png)

Hình 26.2. Mạch điện tự động điều chỉnh cường độ sáng của LED theo điều kiện chiếu sáng xung quanh

**b)** Kết nối bo mạch Arduino Uno với máy tính qua cổng USB

Mở ứng dụng Arduino IDE trên máy tính và chọn phím chức năng "Select board" trên thanh công cụ của IDE để kiểm tra xem IDE có tự động nhận dạng được bo mạch Arduino Uno đang được nối với máy tính hay không? Nếu không, ta phải chọn "Select Other Board and Port" từ danh sách thả xuống để hướng dẫn máy tính nhận dạng bo mạch Arduino Uno một cách thủ công.

*Bước 2:* Lập trình cho vi điều khiển trên IDE theo mẫu sau:

```cpp
// Khai báo các hằng số
const int sensorPin = A0;  // Chân nối với điện trở quang
const int ledPin = 9;      // Chân nối với LED
// Khởi tạo các biến số
int sensorValue = 0;       // Giá trị đọc từ điện trở quang (ĐTQ)
int sensorMin = 1023;      // Giá trị khi ĐTQ được chiếu sáng yếu nhất
int sensorMax = 0;         // Giá trị khi ĐTQ được chiếu sáng mạnh nhất

void setup(){
// Dùng LED trên bo để báo hiệu quá trình hiệu chuẩn điện trở quang
pinMode(LED_BUILTIN, OUTPUT);
```

<!-- pdf:143 -->
```cpp
Serial.begin(9600);
}

void loop() {
  // Tiến hành thủ tục hiệu chuẩn ĐTQ trong 5s đầu tiên
  calib();
  // Đọc giá trị trên ĐTQ
  sensorValue = analogRead(sensorPin);
  // Ánh xạ giá trị đọc được sang dải giá trị đã hiệu chuẩn
  sensorValue = map(sensorValue, sensorMin, sensorMax, 255, 0);
  // Xử lí trường hợp giá trị ĐTQ nằm ngoài dải hiệu chuẩn
  sensorValue = constrain(sensorValue, 0, 255);
  // Xuất ra tín hiệu điều chế độ rộng xung để điều chỉnh độ sáng thích hợp cho LED
  analogWrite(ledPin, sensorValue);
  delay(50);
  Serial.println(sensorValue);
}

void calib() {
  // Báo hiệu bắt đầu hiệu chuẩn điện trở quang, bật sáng LED
  digitalWrite(LED_BUILTIN, HIGH);
  // Quá trình hiệu chuẩn diễn ra trong 5s, bao gồm 2 hành động:
  // - Che kín điện trở quang;
  // - Ngừng che, rọi trực tiếp đèn pin/flash vào điện trở quang
  while (millis() < 5000) {
    sensorValue = analogRead(sensorPin);
    // Ghi lại giá trị khi ĐTQ được chiếu sáng yếu nhất
    if (sensorValue > sensorMax) {
      sensorMax = sensorValue;
    }
    // Ghi lại giá trị khi ĐTQ được chiếu sáng mạnh nhất
    if (sensorValue < sensorMin) {
      sensorMin = sensorValue;
    }
    delay(50);
  }
  // Báo hiệu kết thúc quá trình hiệu chuẩn, tắt LED
  digitalWrite(LED_BUILTIN, LOW);
}
```

Gõ đoạn mã nguồn vào cửa sổ lập trình của Arduino IDE rồi thử biên dịch và nạp vào vi điều khiển. Rà soát kĩ đoạn mã nguồn cho đến khi:

- Quá trình biên dịch và nạp chương trình vào vi điều khiển không bị báo lỗi;
- Các giá trị hợp lí của biến sensorValue được hiển thị trên cửa sổ truyền thông.

*Bước 3:* Kiểm tra, đánh giá hoạt động của mạch điện

**a)** Biên dịch và nạp lại chương trình trên vào vi điều khiển. Hiệu chuẩn điện trở quang bằng cách che kín và rọi đèn theo hướng dẫn trong đoạn mã nguồn đã cho.

**b)** Đánh giá hoạt động của mạch điện so với yêu cầu cũng như các đề xuất cải tiến (nếu có).

<!-- pdf:144 -->
## IV – TỔNG KẾT, ĐÁNH GIÁ KẾT QUẢ THỰC HÀNH
<!-- ocr-ok: đối chiếu ảnh trang 144, OCR đọc nhầm "TỔNG" và "QUẢ" ở tiêu đề -->

1. Học sinh hoàn thành báo cáo theo mẫu, thảo luận và tự đánh giá.
2. Giáo viên đánh giá dựa trên quá trình theo dõi và chấm bài báo cáo của học sinh.

> **BÁO CÁO THỰC HÀNH VI ĐIỀU KHIỂN**
>
> Họ và tên: ...
>
> Lớp: ...
>
> **1.** Phân tích cơ chế hoạt động của mạch:
>
> **2.** Đo lường, kiểm tra hoạt động của mạch:
>
> | Lần đo | Trạng thái (cường độ sáng) của LED | Ghi chú |
> |---|---|---|
> | 1 | | Chiếu sáng **yếu** |
> | 2 | | Chiếu sáng **tự nhiên** |
> | 3 | | Chiếu sáng **mạnh** |
>
> Nhận xét: ...
>
> **3.** Đánh giá kết quả và kết luận:
>
> - Mạch điện có hoạt động đúng yêu cầu hay không?
> - Các đề xuất cải tiến (nếu có).

## 🚀 Vận dụng

Tìm hiểu, thiết kế một mạch tự động báo cháy ứng dụng bo mạch lập trình vi điều khiển.

## 📷 Danh sách hình trong bài

| Mã hình | Trang PDF | Vị trí | Chú thích |
|---|---|---|---|
| H12-cong_nghe_dien_dien_tu-b26-01 | 141 | Mục I.3 | Hình 26.1. Sơ đồ mạch điều khiển |
| H12-cong_nghe_dien_dien_tu-b26-02 | 142 | Mục III (Bước 1.a) | Hình 26.2. Mạch điện tự động điều chỉnh cường độ sáng của LED theo điều kiện chiếu sáng xung quanh |
