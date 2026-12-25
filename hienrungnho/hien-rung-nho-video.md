---
name: hien-rung-nho-video
description: Dùng khi làm tập video mới cho trang Hiên Rừng Nhỏ (chuyện Đô Xu, ký ức tuổi thơ). Hướng dẫn từng bước từ chọn chủ đề, kịch bản, prompt Google Flow đến lời kể, nhạc, dựng và đăng.
---

> **Bản cũ (hoạt hình 2D).** Quy trình đang dùng: `.claude/skills/hien-rung-nho-video/SKILL.md`.

# Làm một tập video Hiên Rừng Nhỏ, từng bước

Làm lần lượt từ Bước 1 đến Bước 9. Mỗi bước ghi rõ: **Làm gì**, **Gửi gì cho chủ trang**, **Xong khi nào**. Trả lời bằng tiếng Việt, xưng "tôi", gọi "bạn". Mỗi lần nhắn chỉ nói đúng việc của bước hiện tại và việc tiếp theo chủ trang cần làm.

| Bước | Việc | Ai làm |
|---|---|---|
| 1 | Chọn chủ đề | Agent đề xuất, chủ trang chọn |
| 2 | Lên kịch bản 4 cảnh - 6 cảnh | Agent |
| 3 | Bối cảnh, nhân vật, hình ảnh | Agent |
| 4 | Hình đầu cảnh và prompt cho Flow | Agent viết, chủ trang tạo clip |
| 5 | Tìm câu trích và viết lời kể | Agent nháp, chủ trang sửa hoặc duyệt |
| 6 | Thu giọng đọc | Agent |
| 7 | Nhạc và âm thanh | Agent |
| 8 | Dựng video và kiểm tra | Agent |
| 9 | Sửa, chốt, đăng | Cả hai |

Bước 5 có thể làm song song trong lúc chủ trang đang tạo clip ở Bước 4.

---

## Bước 1. Chọn chủ đề

**Làm gì**
- Nếu chủ trang đã nêu chủ đề, dùng luôn, sang Bước 2.
- Nếu chưa, đề xuất 3 chủ đề. Mỗi chủ đề phải có đủ 3 thứ: một **đồ vật** gợi nhớ, một **ký ức ngày xưa** có Ba Mẹ và Đô Xu, một **việc nhỏ hôm nay** người xem làm theo được.
- Không trùng tập đã làm. Đã làm: "Về ngồi trước hiên", "Tấm hình cũ".

**Gửi gì**

```
1. <Tên tập>: đồ vật <...>, ký ức <...>, việc nhỏ hôm nay <...>
2. ...
3. ...
Tôi khuyên làm số <...> vì <một câu>.
```

**Gợi ý sẵn:** bữa cơm chiều (cái mâm cũ), xe đạp của Ba (chuông xe), đêm cúp điện (cây đèn dầu), cây ổi sau nhà (trái ổi), tiếng rao đầu ngõ (cây kem), áo mới ngày Tết (cái áo).

**Xong khi** chủ trang chọn một chủ đề.

## Bước 2. Lên kịch bản 4 cảnh

**Làm gì:** điền chủ đề vào khung cố định này. Không thêm cảnh thứ năm. Cả video 60 đến 75 giây.

| Cảnh | Vai trò | Thời lượng |
|---|---|---|
| 1 | Hiện tại. Xu lớn ở một mình, yên tĩnh. Câu trích và câu suy ngẫm nằm ở đây | 15 giây |
| 2 | Hiện tại. Xu lớn cầm **đồ vật** lên, mỉm cười nhớ lại | 10 giây |
| 3 | Ngày xưa, màu phim cũ. Ba, Mẹ, Đô nhỏ, Xu nhỏ cùng làm việc gắn với đồ vật | 20 giây |
| 4 | Hiện tại. Xu lớn và anh Hai (Đô lớn) bên nhau, làm **việc nhỏ hôm nay** | 15 giây |
| Kết | Logo, lời chúc vui, câu hỏi mời bình luận | 8 giây |

**Gửi gì:** mỗi cảnh 2 câu kể chuyện gì xảy ra.

**Xong khi** mạch chuyện liền từ cảnh 1 tới kết. Chưa cần chờ duyệt, gửi chung với Bước 3.

## Bước 3. Bối cảnh, nhân vật, hình ảnh

**Làm gì:** với từng cảnh, điền phiếu này:

```
CẢNH <số>
- Ở đâu, lúc nào:
- Ánh sáng, không khí:
- Ai có mặt, ngồi hay đứng ở đâu:
- Mặc gì:
- Đang làm gì (chỉ 1 đến 2 cử động nhỏ):
- Đồ vật phải có:
- Hiệu ứng thêm lúc dựng (mưa, lá, khói trà, đom đóm):
- Hình mẫu dùng:
```

**Nhân vật cố định**
- Đô nhỏ: nón đỏ đội ngược, áo thun xám có túi, quần short sẫm.
- Xu nhỏ: nón rơm nơ hồng, đầm hoa xanh.
- Xu lớn: tóc nâu cột đuôi ngựa, đầm hoa xanh. Là người kể chuyện.
- Đô lớn (anh Hai): nón đỏ đội ngược, áo thun xám, quần short sẫm.
- Ba, Mẹ: chỉ có ở cảnh xưa. Mẹ đội nón lá.

**Hình mẫu** ở `/mnt/project-files/Video Tam hinh cu/` (các file "Mau ...", nhà xưa, khung đầu cảnh). Logo ở `/mnt/project-files/Bo nhan dien Hien Rung Nho - v4/`. Dùng đúng hình mẫu, không tự vẽ lại nhân vật. Thiếu hình nào thì xin chủ trang hình đó.

**Gửi gì:** kịch bản và 4 phiếu, viết gọn.

**Xong khi** chủ trang đồng ý hoặc sửa xong.

## Bước 4. Đưa qua Google Flow

Chủ trang tự bấm tạo clip trong Flow. Agent lo hình và lời yêu cầu. Làm **từng cảnh một**, xong cảnh này mới sang cảnh sau.

**4a. Làm hình khung đầu.** Ghép nhân vật từ hình mẫu vào bối cảnh, dọc 9:16. Đặt tên `Khung dau canh <số>.png`. Nếu cảnh cần bối cảnh mới chưa có hình, viết prompt tạo hình cho chủ trang tạo trước.

**4b. Viết prompt để dán.** Mẫu:

```
Dùng hình tôi tải lên làm khung hình đầu tiên. Tạo video dọc 9:16, 8 giây, phong cách hoạt hình 2D ấm áp giống hệt hình.
Bối cảnh: <nơi chốn, ánh sáng>.
Nhân vật: <ai, ngồi hoặc đứng ở đâu>. Giữ nguyên khuôn mặt, tóc, quần áo như trong hình.
Chuyển động: <cử động 1>, sau đó <cử động 2>. Chậm rãi, tự nhiên. <Ai> ngồi yên một chỗ.
Máy quay đứng yên. Không thêm người, không thêm chữ, không lời thoại, không nhạc.
```

**4c. Nhắn chủ trang**

```
Cảnh <số>: tải lên đúng 1 hình này: <tên file>
Rồi dán prompt này: <prompt>
Tạo xong gửi clip lại cho tôi.
```

**4d. Xem clip nhận về:** mặt có đúng không, tay có méo không, có gì lạ xuất hiện không. Đạt thì sang cảnh sau. Chưa đạt thì viết prompt sửa đúng chỗ sai.

**Lưu ý đã rút ra**
- Chỉ dùng khung đầu. Không đưa khung cuối, hình sẽ dính vào cuối clip.
- Không nhắc mưa, gió, mây, lá bay trong prompt. Flow sẽ cho mưa rơi cả trong nhà. Mấy thứ này thêm ở Bước 8.
- Nếu Flow hỏi lại hoặc đưa lựa chọn, viết sẵn câu trả lời để chủ trang dán.

**Xong khi** có đủ 4 clip đạt.

## Bước 5. Tìm câu trích và viết lời kể

**5a. Tìm câu mở đầu.** Tìm trên mạng 3 câu trích từ sách hợp chủ đề, chạm lòng người. Kiểm tra đúng tác giả, đúng sách. Không kiểm được nguồn thì nói rõ và không ghi tên ai lên video. Khuyên dùng 1 câu.

**5b. Viết lời nháp** theo số chữ:

| Phần | Viết gì | Số chữ |
|---|---|---|
| Mở đầu | Câu trích | 15 đến 25 |
| Cảnh 1 | Một câu suy ngẫm của người kể, nối từ câu trích | 25 đến 35 |
| Cảnh 2 | Cầm đồ vật lên, cảm giác lúc đó | 25 |
| Cảnh 3 | Ngày xưa: Ba làm gì, Mẹ làm gì, hai anh em làm gì | 50 |
| Cảnh 4 | Việc nhỏ hôm nay, lời rủ người xem thử, một câu đọng lại | 40 |
| Kết | Lời chúc vui và một câu hỏi về ký ức của người xem | 20 |

Giọng văn: như người thật ngồi nhớ lại, có chi tiết nhìn thấy được. Không dạy đời, không nói chung chung. Kết phải vui.

Mẫu đã được chọn ở tập "Tấm hình cũ", học giọng văn, không chép lại:
- Mở đầu: "Tất cả người lớn đều đã từng là trẻ con, nhưng ít ai trong số họ còn nhớ điều đó." (Saint-Exupéry, Hoàng tử bé)
- Cảnh 1: "Hóa ra, nơi khó quay về nhất không phải là một vùng đất xa xôi, mà là một buổi chiều bình yên của những năm tháng cũ."
- Cảnh 4: "Không có hiên, thì mình kê hai cái ghế ra ban công, rồi gọi anh Hai qua chơi. Tối nay bạn thử nha. Mười lăm phút, không điện thoại. Tuổi thơ đâu có mất. Nó vẫn ngồi đó, đợi mình ghé lại."

**Gửi gì:** lời nháp chia theo từng cảnh để chủ trang sửa hoặc tự viết lại.

**Xong khi** chủ trang duyệt lời. Từ đây đọc **nguyên văn**, không đổi chữ.

## Bước 6. Thu giọng đọc

1. Dùng giọng đã chốt cho Xu lớn: chất giọng từ file mẫu `Giong Me 01 (Harry gui).m4a`, cách đọc của giọng có sẵn "Kim Thanh" trong VieNeu-TTS v3 Turbo. File mẫu chỉ để bắt chước giọng, không dùng lời trong đó, không gửi lên dịch vụ ngoài.
2. Mã có sẵn: `lines6.py` (lời), `gen6.py` (đọc), `voice6.py` (ghép và lấy thời gian từng chữ) trong `/mnt/project-files/Video Tam hinh cu/nguon thay hinh/dung v6/`. Chép sang thư mục tập mới rồi thay lời. Đặt `HF_HUB_DISABLE_XET=1`. Cần cài thêm công cụ hay mở mạng thì xin phép trước.
3. Mỗi đoạn thu ít nhất 3 lần, chọn lần khớp chữ nhất bằng phần mềm nhận dạng lời nói chạy trên máy. Câu nào vấp thì tách ra đọc riêng.
4. Nhanh hơn gốc khoảng 6%. Nghỉ 1 giây sau câu trích, gần 2 giây giữa cảnh 1 và 2.

**Xong khi** mọi câu khớp lời đã duyệt.

## Bước 7. Nhạc và âm thanh

1. Chọn không khí theo chủ đề, nhưng luôn du dương, hơi xưa, chậm rãi: guitar, piano nhẹ, sáo trúc, đàn dây mỏng.
2. Tự soạn (sửa từ `mus6.py`) hoặc dùng nhạc được phép sử dụng.
3. Thêm tiếng của cảnh: mưa, dế, chim, chén đũa, lật sách, chuông xe. Chỉ thoáng nghe.
4. Nhạc nhỏ hơn giọng khoảng 12 dB. Cả video khoảng -15 LUFS, đỉnh không quá -1,5 dBFS.

**Xong khi** nghe rõ lời ở mọi đoạn, nhạc chỉ đỡ phía sau.

## Bước 8. Dựng video và kiểm tra

**Dựng** (sửa từ `vid6.py`, 1080x1920, 30 hình mỗi giây):
1. Cắt cảnh theo thời gian từng chữ. Nhắc tới ai thì thấy người đó.
2. Cảnh hiện tại có màu. Cảnh xưa màu nâu phim cũ, có hạt và vết xước.
3. Thêm hiệu ứng ghi trong phiếu ở Bước 3. Mưa chỉ rơi ngoài cửa sổ.
4. Phụ đề phía trên, chữ to, đổi vàng theo chữ đang đọc, không che mặt.
5. Câu trích chữ nghiêng. Tên tác giả và tên sách nằm phía dưới, nền tối mờ, chỉ hiện lúc đọc câu trích.
6. Tên "Hiên Rừng Nhỏ" góc trên bên phải.
7. Màn hình kết: logo tròn, lời chúc, khung câu hỏi, Đô Xu nhỏ nhảy vui.

**Kiểm tra trước khi gửi**
- [ ] Lời đọc đúng nguyên văn
- [ ] Xem hình rải đều suốt video: chữ, mặt, tay, mưa đều ổn
- [ ] Nét mặt hợp với lời (câu buồn thì không cười tươi)
- [ ] Nhạc nhỏ hơn giọng, đúng độ dài, đúng khổ dọc
- [ ] Kết vui, có câu hỏi mời bình luận

**Gửi gì:** file video, 3 đến 4 dòng nói có gì trong video, và đúng giây nào cần chủ trang nghe lại, vì agent không nghe được bằng tai.

## Bước 9. Sửa, chốt, đăng

1. Chủ trang góp ý chỗ nào thì sửa đúng chỗ đó. Phần đã chốt giữ nguyên. Lưu thành bản v2, v3, không ghi đè.
2. Khi chủ trang nói chốt, viết bài đăng:

```
Tiêu đề: <dưới 10 chữ>
Caption: <2 đến 3 câu, câu cuối là câu hỏi mời bình luận>
Hashtag: #hienrungnho <4 đến 6 hashtag hợp chủ đề>
```

3. Lưu video, hình, mã nguồn vào `/mnt/project-files/Video <tên tập>/`.
4. Ghi tên tập vào danh sách đã làm và đề xuất 3 chủ đề kế tiếp.

---

## Ví dụ chạy thử: "Bữa cơm chiều"

- **Bước 1:** đồ vật là cái mâm nhôm cũ. Ký ức là cả nhà ăn cơm ngoài hiên. Việc nhỏ hôm nay là ăn một bữa không điện thoại.
- **Bước 2:** (1) Xu lớn dọn bếp một mình lúc chiều. (2) Xu lấy cái mâm cũ ra lau, mỉm cười. (3) Ngày xưa, Mẹ bưng nồi cơm, Ba gắp cá cho hai đứa, Đô Xu giành nhau miếng cơm cháy. (4) Xu lớn dọn cơm lên chính cái mâm đó, anh Hai tới ăn cùng.
- **Bước 3, cảnh 2:** bếp nhỏ, nắng chiều vàng. Xu lớn đứng bên bàn, đầm hoa xanh, tay lau cái mâm rồi dừng lại mỉm cười. Hiệu ứng thêm: bụi nắng.
- **Bước 4, prompt cảnh 2:** "Dùng hình tôi tải lên làm khung hình đầu tiên. Tạo video dọc 9:16, 8 giây, phong cách hoạt hình 2D ấm áp giống hệt hình. Bối cảnh: gian bếp nhỏ, nắng chiều vàng. Nhân vật: cô gái đứng bên bàn, giữ nguyên khuôn mặt, tóc, quần áo như trong hình. Chuyển động: cô lau chiếc mâm nhôm cũ, sau đó dừng tay, nhìn chiếc mâm và mỉm cười. Chậm rãi, tự nhiên, cô đứng yên một chỗ. Máy quay đứng yên. Không thêm người, không thêm chữ, không lời thoại, không nhạc."
- **Bước 5, cảnh 3 nháp:** "Hồi đó cơm chỉ có đĩa cá kho với tô canh rau. Ba gắp miếng ngon nhất cho hai đứa, rồi nói ba no rồi. Mẹ ngồi cười, xới thêm cơm. Hai anh em giành nhau miếng cơm cháy, giòn rụm, vang cả hiên nhà."
- **Bước 7:** nhạc guitar và sáo trúc, thêm tiếng chén đũa khẽ và tiếng gà chiều.
- **Kết:** "Chúc nhà bạn tối nay đủ mặt, đủ tiếng cười. Món nào của mẹ bạn nhớ nhất?"
