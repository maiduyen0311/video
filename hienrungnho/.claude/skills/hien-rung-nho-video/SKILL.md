---
name: hien-rung-nho-video
description: Quy trình làm video 3D cho kênh Hiên Rừng Nhỏ (Đô, Xu, Ba, Mẹ; ký ức, gia đình, chữa lành). Dùng khi chọn chủ đề, viết kịch bản, tìm danh ngôn/ca dao/trích sách, soạn prompt Google Flow từng cảnh, kiểm tra clip Flow trả về, ghép clip, thêm lời, nhạc và xuất video.
---

# Làm video 3D Hiên Rừng Nhỏ

Trả lời bằng tiếng Việt, xưng "tôi", gọi "bạn". Bản này thay cho `hienrungnho/hien-rung-nho-video.md`.
**Phạm vi:** chỉ dùng cho `hienrungnho/`. Không áp dụng cho `@khamphavui88/` hay dự án khác, và không lấy quy tắc của dự án khác vào đây. File mới của kênh đều đặt trong `hienrungnho/`. Đường dẫn trong skill tính từ `d:/DuyenNguyen/Video/`.
Chủ kênh tự bấm tạo trong Flow; Claude soạn yêu cầu, kiểm clip, ghép phim. Mỗi lần nhắn chỉ nêu việc đang làm và đúng một việc chủ kênh cần làm tiếp.

| Bước                  | Claude làm                             | Chủ kênh làm                    | Xong khi                              |
| --------------------- | -------------------------------------- | ------------------------------- | ------------------------------------- |
| 1. Chủ đề             | Đưa 3 đề tài, khuyên 1                 | Chọn                            | Có 1 đề tài                           |
| 2. Kịch bản, ngữ cảnh | Viết bảng cảnh                         | Góp ý                           | Được duyệt                            |
| 3. Câu chữ            | Đưa 3 câu có nguồn, viết lời kể        | Chọn, sửa                       | Lời được duyệt, từ đây đọc nguyên văn |
| 4. Hình và clip Flow  | Soạn yêu cầu từng cảnh                 | Tạo trong Flow, lưu vào thư mục | Đủ clip                               |
| 5. Kiểm clip          | Xem khung hình, chấm, viết yêu cầu sửa | Tạo lại cảnh hỏng               | Mọi cảnh đạt                          |
| 6. Ghép               | Giọng, nhạc, phụ đề, xuất video        | Xem, nghe, góp ý                | Chủ kênh nói chốt                     |
| 7. Đăng               | Tiêu đề, chú thích, hashtag            | Đăng                            |                                       |

## Cách làm hiện tại (chủ kênh dặn 27/12/2026, ưu tiên hơn các phần dưới nếu khác nhau)

**Mỗi tập chỉ có 3 clip Flow.** Còn lại là hình tĩnh 2D ghép vào, cho máy quay trôi chậm. Cả tập dùng một phong cách **2D vẽ tay** (clip lẫn hình) để không lệch nét; phần 3D ở Bước 4 chỉ dùng khi chủ kênh yêu cầu lại.
- Dành 3 clip cho: hình ảnh cảm xúc nhất, một cảnh hành động ngày xưa, cảnh kết ở hiện tại. Một clip được dùng lại hai lần với cỡ khung khác nhau.
- Vẽ hình bối cảnh trước, rồi hình có nhân vật, rồi sửa từ chính hình đó ra khung đầu của clip để căn phòng và mặt người giữ nguyên.
- Câu mở đầu phải chạm lòng và gây tò mò ngay 3 giây đầu, giữa phim mới cho câu trả lời.
- Tham khảo thêm `Gửi nhớ sổ kịch bản Hiên Rừng Nhỏ.docx` (mạch kể, prompt 2D) và `hien-rung-nho-video.md`.
- Mẫu: `Tập 4 - Trua he tron ngu/` (`KICH-BAN.md`, `FLOW.md`).

**Mỗi tập xuất 2 bản:**

| | Reels | TikTok |
|---|---|---|
| Lời | Giọng Trang kể, có phụ đề | Không giọng, lời rút gọn thành chữ trên hình |
| Nhạc | Giai điệu nhẹ, không lời, thấp hơn giọng khoảng 12 dB để lời kể nổi bật | Xuất không nhạc; chủ kênh lồng nhạc (sound) trong ứng dụng TikTok khi đăng |
| Dài | 60–90 giây | Khoảng 45 giây |
| Chữ | Không che mặt | Mỗi lần tối đa 2 dòng, đủ lâu để đọc; tránh khoảng 1/5 dưới cùng và mép phải vì nút của TikTok che |
| Tên file | `<Tên tập> - Reels v1.mp4` | `<Tên tập> - TikTok v1.mp4` |

Không lấy bản đã lồng nhạc trong TikTok đem đăng sang Reels.

## Bước 1. Chủ đề

Mỗi đề tài cần đủ: một **đồ vật/âm thanh** gợi nhớ, một **ký ức cụ thể**, một điều **"hóa ra"** lớn lên mới hiểu, một **việc nhỏ làm được tối nay**. Thiếu "hóa ra" thì chưa đủ thành tập.
Kho đề tài: `hienrungnho/kich-ban/00-dinh-huong-kenh.md`, `canh-cua-hien-10-tap.md`. Xem ngày hiện tại để gợi ý theo mùa (Tết, Vu Lan, tựu trường, Trung thu).

## Bước 2. Kịch bản

Video dọc 9:16, 60 đến 90 giây, 6 đến 9 cảnh, mỗi cảnh là một clip. Mạch: câu mồi trong 3 giây đầu → ký ức → chi tiết lạ → "hóa ra" → hiện tại → việc nhỏ tối nay → câu hỏi mời bình luận. Buồn cỡ nào cũng kết ở điều ấm.

Bảng: `Cảnh | Giây | Ở đâu, lúc nào, ánh sáng | Ai, làm gì (một hành động chính) | Cỡ cảnh, máy quay | Lời kể | Âm thanh`.

- Có toàn cảnh, trung cảnh, cận tay hoặc đồ vật xen nhau. Cận tay, bóng lưng, đồ vật vừa đẹp vừa ít lỗi.
- Cảnh cảm xúc nhất phải kể được bằng hình, tắt tiếng vẫn hiểu.
- Tốc độ đọc khoảng 3 tiếng mỗi giây, chừa ít nhất 2 chỗ lặng.

## Bước 3. Câu chữ

Đọc `kho-cau-chu.md` (trang, sách nên tìm, câu đã kiểm). Tìm thêm trên mạng theo đúng chủ đề của tập.

- Đưa 3 câu, mỗi câu ghi tác giả, tác phẩm, link nguồn, tình trạng kiểm chứng. Mỗi tập chỉ dùng 1 câu trích, thêm tối đa 1 câu ca dao.
- Câu chưa kiểm được thì không gắn tên ai. Trang "danh ngôn hay" không tính là nguồn. Không tự chế câu rồi gán cho sách.
- Chỉ trích ngắn, ghi tên tác giả và tác phẩm lên hình. Tự dịch thì ghi "tạm dịch".
- Câu trích phải khớp với hành động trong cảnh. Bỏ câu đó đi mà video không mất gì thì chọn câu khác.
- Giọng văn: xưng "mình", giọng Nam nhẹ, câu ngắn, mỗi câu một hình. Không dạy đời, không chê thời nay.
- Kiểm xong câu nào thì thêm vào `kho-cau-chu.md`.

## Bước 4. Yêu cầu cho Flow

**Phong cách 3D (dán nguyên văn vào mọi prompt):**

```
High-quality 3D animated feature film look, fully modeled 3D characters with real volume, soft skin shading, detailed individual hair strands, realistic fabric texture, physically based materials, global illumination, cinematic lighting, shallow depth of field. Not 2D, not flat illustration, no outlines, no cel shading.
```

Clip Tập 1 bị ra tranh 2D vì prompt ghi "2D" và hình mẫu cũng là tranh 2D. Vì vậy **không đưa hình 2D thẳng vào bước tạo video**: chuyển sang hình 3D trước, rồi mới làm video. Thứ tự đúng:

1. **Hình mẫu nhân vật 3D, chuyển từ hình 2D chủ kênh đã vẽ** (thư mục `nhân vật/`), làm một lần, dùng mọi tập: `hienrungnho/flow/00-nhan-vat-3d.md`. Lưu ở `hienrungnho/nhan-vat-3d/`.
2. **Hình bối cảnh 3D** của tập, không có người.
3. **Hình khung đầu** từng cảnh, ghép (1) và (2). Duyệt hình rồi mới làm video, vì sửa hình rẻ hơn sửa clip.
4. **Video** từ khung đầu đã duyệt.

Làm từng cảnh một. Cảnh 1 đạt mới soạn cảnh 2. Mỗi yêu cầu gửi theo khuôn:

```
CẢNH <số> - <tên>
Chế độ: Tạo hình | Frames to Video | Ingredients to Video
Tải lên: <đường dẫn file>
Khổ dọc 9:16, <số> giây
Prompt: <tiếng Anh, một khối để dán>
Lưu thành: hienrungnho/Tap XX - <tên>/canh/canh <số>.mp4
```

Prompt video viết theo thứ tự: cỡ cảnh và máy quay → ai, giữ nguyên mặt và quần áo như hình → một hành động chính, một cử động phụ → nơi chốn, ánh sáng → phong cách 3D → `ambient sound only, no speech, no music, no text, no subtitles`.

- Cho nhân vật sống: chớp mắt, thở, tóc và vải lay nhẹ. Máy quay chỉ một chuyển động chậm.
- Không nhắc mưa trong cảnh có cả trong nhà lẫn ngoài trời, Flow từng cho mưa rơi trong nhà. Mưa thêm lúc dựng.
- Khung cuối chỉ dùng khi thật cần biến đổi A sang B; hình khung cuối từng bị dính cứng ở cuối clip.
- Tính năng Flow (theo trang trợ giúp, xem 25/12/2026): Omni Flash 1.2 nhận khung đầu/cuối, hình tham chiếu, sửa clip có sẵn, 3–10 giây (gói trả phí 3–15 giây, có nối dài). Veo 3.1 Lite 720p, 4/6/8 giây, dùng hình tham chiếu thì chỉ 8 giây. Có nhân vật lưu sẵn, gọi bằng `@Tên`. Flow hay đổi; nếu màn hình của chủ kênh khác thì xem lại https://support.google.com/flow/answer/16352836

## Bước 5. Kiểm clip

Trích ít nhất 1 khung mỗi giây, ghép thành bảng rồi xem bằng mắt. ffmpeg: `C:/Python311/Lib/site-packages/imageio_ffmpeg/binaries/`.

- [ ] Đúng chất 3D, không ngả sang tranh vẽ
- [ ] Đúng mặt, tuổi, tóc, quần áo so với hình 2D gốc, hình mẫu 3D và cảnh trước
- [ ] Tay, ngón, chân, mắt, miệng bình thường; đồ vật không biến dạng, không xuất hiện thêm
- [ ] Đúng hành động, đúng cảm xúc của lời kể
- [ ] Bối cảnh Việt Nam, đúng thời; chữ lạ không xuất hiện
- [ ] Ánh sáng và hướng nhìn nối được với cảnh trước, sau

Báo mỗi cảnh: **Đạt**, **Dùng được, cắt giây a đến b**, hoặc **Làm lại** kèm lỗi ở giây mấy và prompt mới. Chỉ sửa chỗ sai, giữ phần đã tốt. Hỏng 3 lần thì đổi góc máy hoặc đơn giản hóa hành động. Thiếu hình nào để ghép thì soạn thêm yêu cầu cho hình đó.

## Bước 6. Ghép phim

Lệnh chi tiết ở `hienrungnho/HUONG-DAN.md`. Mẫu bản dựng: `studio/src/Tap3D.tsx`.

1. Lời: `kich-ban/tapXX-3d.json`. **Giọng kể đã chốt 25/12/2026: giọng "Trang"** (mẫu `giong/Trang-voice.wav`), chủ kênh tự tạo bằng công cụ của mình. Mỗi tập: Claude soạn lời để dán, chủ kênh tạo file, Claude thêm khoảng nghỉ và làm ấm bằng `cong-cu/xu_ly_giong_tao_san.py`. Không dùng lại giọng Mẹ nhái (bị góp ý là cứng, ngắt nhấn nặng).
   Lời cho giọng đọc: câu ngắn, dùng "..." ở chỗ lắng, tránh chữ dấu nặng, dấu ngã ở chỗ cần êm ("có lần" thay "có bữa"). Nghỉ khoảng 1,5 giây sau câu "mình mới hiểu" và trước lời nhắn cuối.
2. Nhạc: tự tạo bằng `cong-cu/tao_nhac_3d.py`, hoặc nhạc có giấy phép dùng được. Nhạc thấp hơn giọng khoảng 12 dB.
3. Cắt cảnh theo mốc giọng, nhắc tới ai thì thấy người đó. Ngày xưa ngả vàng ấm, không phủ nâu dày làm mất chất 3D.
4. Phụ đề to, không che mặt. Tên tác giả hiện cùng câu trích. Cuối phim có câu hỏi và logo.
5. Xuất 1080×1920, 30 hình/giây. Xem lại khung rải đều, đo âm lượng (khoảng -15 LUFS, đỉnh dưới -1,5 dB). Claude không nghe được bằng tai: chỉ rõ giây nào cần chủ kênh nghe lại.
6. Bản mới lưu v2, v3, không ghi đè bản cũ.

**Kiểu video nhạc và câu hay** (chủ kênh dặn 25/12/2026, mẫu `studio/src/Tap2MuaDong.tsx`): nhạc piano, chữ trên hình và giọng Trang đọc mọi câu chữ đó (tạo bằng `cong-cu/doc_trang.py`, chừa lại tên tác giả không đọc); không chữ kể chuyện. Câu trích chạm lòng nhất hiện đủ ngay khung hình đầu, mỗi cảnh sau một câu cùng mạch. Không ghi tên bài hát, tác giả bài hát lên hình. Kiểu này được dùng nhiều câu trích.
Bỏ tiếng gốc của clip Flow: Flow từng tự sinh tiếng hú. Nhạc nền chỉ dùng bản thu piano thật của tác phẩm nổi tiếng, phạm vi công cộng (kho `nhac/`, ghi nguồn ở `nhac/nguon.md`); ưu tiên bài ai cũng nhận ra như Für Elise; không tự tổng hợp đàn dây, pad vì chủ kênh nghe ra tiếng hú. Nhạc lùi xuống khi có lời đọc. Nhạc có bản quyền thì chờ chủ kênh đưa file được phép dùng hoặc thêm trong ứng dụng.
Lời đọc và chữ dùng "mền", không dùng "chăn" (chủ kênh chọn 25/12/2026).

## Bước 7. Đăng

Tiêu đề dưới 10 chữ; chú thích 2 đến 3 câu, câu cuối là câu hỏi; `#hienrungnho` và 4 đến 6 hashtag. Nhắc bật nhãn nội dung tạo bằng AI trên nền tảng đăng.

## Nhân vật cố định
**Hình 2D chủ kênh vẽ là bản gốc.** Mọi nhân vật 3D phải chuyển từ các hình này: giữ nguyên mặt, tóc, quần áo, màu, tỉ lệ; không thiết kế lại, không tạo nhân vật mới chỉ từ mô tả chữ. Khi hình 3D lệch hình 2D thì sửa hình 3D. Cần dáng hay biểu cảm nào thì tìm trong các hình 2D trước.

| Ai | Hình 2D gốc (`nhân vật/`) | Nhận dạng |
|---|---|---|
| Đô nhỏ (anh Hai, 8–10 tuổi, prompt ghi 9) | `DoXu04, 05, 06.png` | Nón đỏ đội ngược, áo thun xám có túi ngực, quần short xanh đen, vớ trắng, giày nâu xám |
| Xu nhỏ (6–8 tuổi, prompt ghi 7) | `DoXu04, 05, 06.png` | Tóc ngắn đen có mái, nón rơm nơ hồng, đầm hoa xanh, vớ trắng, sandal nâu |
| Đô lớn (27–29 tuổi, prompt ghi 28) | `Do-27t.png, _01, _02` | Nón đỏ đội ngược, áo thun xám có túi, quần short sẫm, đồng hồ nâu, giày nâu xám |
| Xu lớn (25–27 tuổi, người kể, prompt ghi 26) | `Xu-25t.png, _01, _02` | Tóc nâu đậm cột thấp lệch vai, nón rơm nơ hồng, đầm hoa xanh có nơ cổ, tay lửng bèo nhún, vớ trắng, sandal nâu |
| Ba (33–35 tuổi, prompt ghi 35) | `BaMe02.png` | Tóc đen ngắn hơi rối, da ngăm, áo thun xanh than, khăn trắng vắt cổ, quần short đen, dép kẹp |
| Mẹ (33–35 tuổi, prompt ghi 33) | `BaMe02.png` | Tóc đen búi thấp, áo hồng tím cài nút tay lửng, quần đen, dép kẹp, nón lá quai đỏ |

Tuổi do chủ kênh chốt ngày 25/12/2026; Đô luôn hơn Xu 2 tuổi, ký ức cách hiện tại khoảng 19 năm. Hình 2D của Đô nhỏ, Xu nhỏ trông bé hơn tuổi này: giữ mặt, tóc, quần áo nhưng làm người cao hơn, tay chân dài hơn, đầu nhỏ lại. Lời nói, hành động cũng phải hợp tuổi học sinh tiểu học.

Xu gọi Đô là "anh Hai". Không dùng hình thật của các bé để tạo hình hay video.
Đã làm: "Về ngồi trước hiên" (Tập 1), "Trưa hè trốn ngủ" (Tập 2). Đang làm: "Trưa hè trốn ngủ" bản tự sự (`Tập 4 - Trua he tron ngu/`). Có bản nháp: "Đêm cúp điện".
