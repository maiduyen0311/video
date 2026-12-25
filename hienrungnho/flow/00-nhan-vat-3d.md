# Chuyển nhân vật 2D của bạn thành 3D (làm một lần, dùng cho mọi tập)

Nguyên tắc: **hình 2D của chủ kênh là bản gốc**. Flow chỉ đổi cách thể hiện từ tranh sang 3D, giữ nguyên mặt, tóc, quần áo, màu, tỉ lệ. Riêng Đô nhỏ và Xu nhỏ: hình 2D trông nhỏ tuổi hơn dự định nên prompt yêu cầu cao và lớn hơn cho đúng 9 và 7 tuổi.

Trong Flow chọn **tạo hình (Image)**, khổ ngang 16:9. Mỗi nhân vật: tải lên đúng hình 2D ghi bên dưới, dán prompt, tạo vài bản rồi chọn bản giống hình gốc nhất.
Làm **Xu lớn trước**. Khi chất 3D của Xu lớn đã ưng ý mới làm tiếp, và từ nhân vật thứ hai tải kèm hình Xu lớn 3D (hình thứ hai), thêm câu này vào cuối prompt:

```
Take the character design only from the first image. Use the second image only to match the 3D rendering style, lighting and level of detail; do not copy the person in it.
```

Lưu kết quả vào `hienrungnho/nhan-vat-3d/` đúng tên file bên dưới.

## 1. Xu lớn
- Tải lên: `nhân vật/Xu-25t.png`
- Lưu thành: `hienrungnho/nhan-vat-3d/xu-lon.png`

```
Convert the 2D character in the uploaded image into 3D. Character to convert: the young woman, about 26 years old. Stay faithful to the original drawing: same face shape, same eyes, eyebrows, nose and smile, same hairstyle, same head-to-body proportions, same age, same outfit, same colors and patterns. Do not redesign, do not beautify, do not add or remove accessories. Only change the rendering from flat drawing to full 3D. Details to keep: dark brown hair in a low side ponytail with soft bangs, wide-brim straw hat with a pink ribbon, blue floral midi dress with magenta, turquoise and white flowers, small bow at the neckline, ruffled shoulders, elbow-length sleeves with ruffled cuffs, white socks, brown strap sandals. Character reference sheet on a plain light grey background: full body front view, full body three-quarter view, full body back view, and one large close-up of the face. Identical character in every view, relaxed standing pose, empty hands, five fingers on each hand. High-quality 3D animated feature film look, fully modeled 3D character with real volume, soft skin shading, detailed individual hair strands, realistic fabric texture, physically based materials, global illumination, soft studio key light. Not 2D, not flat illustration, no outlines, no cel shading. No text, no labels, no logo.
```

## 2. Ba
- Tải lên: `nhân vật/BaMe02.png`
- Lưu thành: `hienrungnho/nhan-vat-3d/ba.png`

```
Convert the 2D character in the uploaded image into 3D. Character to convert: only the father, the man in the top row, about 35 years old. Stay faithful to the original drawing: same face shape, same eyes, eyebrows, nose and smile, same hairstyle, same head-to-body proportions, same age, same outfit, same colors and patterns. Do not redesign, do not beautify, do not add or remove accessories. Only change the rendering from flat drawing to full 3D. Details to keep: short messy black hair, tanned skin, bright friendly smile, plain dark navy t-shirt, white towel around his neck, black knee-length shorts, black flip-flops. Character reference sheet on a plain light grey background: full body front view, full body three-quarter view, full body back view, and one large close-up of the face. Identical character in every view, relaxed standing pose, empty hands, five fingers on each hand. High-quality 3D animated feature film look, fully modeled 3D character with real volume, soft skin shading, detailed individual hair strands, realistic fabric texture, physically based materials, global illumination, soft studio key light. Not 2D, not flat illustration, no outlines, no cel shading. No text, no labels, no logo.
```

## 3. Đô nhỏ
- Tải lên: `nhân vật/DoXu05.png`
- Lưu thành: `hienrungnho/nhan-vat-3d/do-nho.png`

```
Convert the 2D character in the uploaded image into 3D. Character to convert: only the little boy standing at the left of the bottom row, about 9 years old. Stay faithful to the original drawing: same face shape, same eyes, eyebrows, nose and smile, same hairstyle, same outfit, same colors and patterns. One change only: the drawing looks younger than intended, so make this child clearly 9 years old, a primary school boy about 130 cm tall, with longer legs and arms, a slimmer face and a smaller head relative to the body than in the drawing, while still instantly recognizable as the same child. Do not redesign, do not beautify, do not add or remove accessories. Only change the rendering from flat drawing to full 3D. Details to keep: bright red baseball cap worn backwards, short black hair showing through the cap opening, big round brown eyes, grey t-shirt with a chest pocket, dark navy shorts, white socks, taupe sneakers. Character reference sheet on a plain light grey background: full body front view, full body three-quarter view, full body back view, and one large close-up of the face. Identical character in every view, relaxed standing pose, empty hands, five fingers on each hand. High-quality 3D animated feature film look, fully modeled 3D character with real volume, soft skin shading, detailed individual hair strands, realistic fabric texture, physically based materials, global illumination, soft studio key light. Not 2D, not flat illustration, no outlines, no cel shading. No text, no labels, no logo.
```

## 4. Xu nhỏ
- Tải lên: `nhân vật/DoXu05.png`
- Lưu thành: `hienrungnho/nhan-vat-3d/xu-nho.png`

```
Convert the 2D character in the uploaded image into 3D. Character to convert: only the little girl standing at the left of the top row, about 7 years old. Stay faithful to the original drawing: same face shape, same eyes, eyebrows, nose and smile, same hairstyle, same outfit, same colors and patterns. One change only: the drawing looks younger than intended, so make this child clearly 7 years old, a primary school girl about 118 cm tall, with longer legs and arms, a slimmer face and a smaller head relative to the body than in the drawing, while still instantly recognizable as the same child. Do not redesign, do not beautify, do not add or remove accessories. Only change the rendering from flat drawing to full 3D. Details to keep: short dark bob hair with bangs, rosy cheeks, straw hat with a pink ribbon, blue floral dress with magenta, turquoise and white flowers and short puffy sleeves, white socks, brown sandals. Character reference sheet on a plain light grey background: full body front view, full body three-quarter view, full body back view, and one large close-up of the face. Identical character in every view, relaxed standing pose, empty hands, five fingers on each hand. High-quality 3D animated feature film look, fully modeled 3D character with real volume, soft skin shading, detailed individual hair strands, realistic fabric texture, physically based materials, global illumination, soft studio key light. Not 2D, not flat illustration, no outlines, no cel shading. No text, no labels, no logo.
```

## 5. Mẹ
- Tải lên: `nhân vật/BaMe02.png`
- Lưu thành: `hienrungnho/nhan-vat-3d/me.png`

```
Convert the 2D character in the uploaded image into 3D. Character to convert: only the mother, the woman in the bottom row, about 33 years old. Stay faithful to the original drawing: same face shape, same eyes, eyebrows, nose and smile, same hairstyle, same head-to-body proportions, same age, same outfit, same colors and patterns. Do not redesign, do not beautify, do not add or remove accessories. Only change the rendering from flat drawing to full 3D. Details to keep: black hair in a low bun, gentle smiling eyes, mauve pink button-up blouse with elbow-length sleeves, loose black trousers, black flip-flops, conical palm-leaf hat with a red chin strap worn in the front view and absent in the face close-up so the hair is visible. Character reference sheet on a plain light grey background: full body front view, full body three-quarter view, full body back view, and one large close-up of the face. Identical character in every view, relaxed standing pose, empty hands, five fingers on each hand. High-quality 3D animated feature film look, fully modeled 3D character with real volume, soft skin shading, detailed individual hair strands, realistic fabric texture, physically based materials, global illumination, soft studio key light. Not 2D, not flat illustration, no outlines, no cel shading. No text, no labels, no logo.
```

## 6. Đô lớn
- Tải lên: `nhân vật/Do-27t.png`
- Lưu thành: `hienrungnho/nhan-vat-3d/do-lon.png`

```
Convert the 2D character in the uploaded image into 3D. Character to convert: the young man, about 28 years old. Stay faithful to the original drawing: same face shape, same eyes, eyebrows, nose and smile, same hairstyle, same head-to-body proportions, same age, same outfit, same colors and patterns. Do not redesign, do not beautify, do not add or remove accessories. Only change the rendering from flat drawing to full 3D. Details to keep: bright red baseball cap worn backwards, short black hair, grey t-shirt with a chest pocket, dark charcoal knee-length shorts, brown leather wristwatch, white socks, taupe canvas sneakers with white soles. Character reference sheet on a plain light grey background: full body front view, full body three-quarter view, full body back view, and one large close-up of the face. Identical character in every view, relaxed standing pose, empty hands, five fingers on each hand. High-quality 3D animated feature film look, fully modeled 3D character with real volume, soft skin shading, detailed individual hair strands, realistic fabric texture, physically based materials, global illumination, soft studio key light. Not 2D, not flat illustration, no outlines, no cel shading. No text, no labels, no logo.
```
