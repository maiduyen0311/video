# Tập 05 Cá mập: prompt vẽ hình bằng Flow (bản đối thoại)

Khớp với kịch bản `tap05-ca-map.md`. **Bản này thay hoàn toàn bộ prompt cũ, mã hình đã đổi.** Flow chỉ vẽ ảnh tĩnh; chuyển động, chữ, con số do Claude thêm lúc dựng.

**Tổng cộng 37 hình:** 35 hình nội dung (H01–H35), 1 hình hai anh em (K03), 1 đồ vật (V01).
**Dùng lại, không cần vẽ:** K01, K02 (hai anh em), R01, R04 (Cá Mập sắt), H36_sunset (nền hoàng hôn), N02 (nền nước tối). Claude đã chép sẵn vào `camap01/flow/`, **đừng xóa hay ghi đè**.
**Nhân vật ít thôi:** hai anh em chỉ lên hình 3 lần (K01, K03, K02). Cá Mập sắt chỉ ở đầu và cuối tập.

## Quy tắc chung

- **Thư mục lưu:** `Video/@khamphavui88/camap01/flow/`, tên file theo mã (`H01.png`).
- **Khổ hình:** ngang 16:9. K03 và V01 nền trắng trơn để tách nền.
- **Hình mẫu:** theo dòng 📎. Ảnh thật để sẵn trong `camap01/mau/`, đính kèm vào để Flow không vẽ sai dáng.
- **Thứ tự vẽ:** H18 trước, chọn xong mới vẽ H19.
- **Nên vẽ thử trước 4 hình** H03, H14, H17, H20 để chốt nét vẽ.

**3 chốt kiểm tra mọi hình:**
1. Không có chữ, số, logo.
2. Cá mập hiền, không máu, không cảnh cắn nhau.
3. Không có hai anh em hay Cá Mập sắt nằm sẵn trong hình H.

## Thứ tự xuất hiện

| Đoạn | Hình |
|---|---|
| INTRO · Cái vây trên mặt nước | H01, R01, K01 |
| S01 · Cái bóng to như xe buýt | H02, H04, H03, V01_a, H05 |
| S02 · Hai bạn nhỏ trong bóng tối | N02, H06, H07, H08, H09 |
| S03 · Trong người cá mập có gì? | H10, H11, H12, H13 |
| S04 · Cái búa, giọt máu và cọng cỏ | H14, H15, H16, H17 |
| S05 · Em bé trong túi và bạn cá đi bộ | H18, H19, H20 |
| S06 · Cụ già dưới băng và ông cố răng bự | H21, H22, H23, H24, H25, H26, V01_b |
| S07 · Ngôi sao trong phim | H27, H28, H29, H30 |
| S08 · Ai mới phải sợ ai? | H31, H32, H33 |
| OUTRO · Bạn Mới | R04, K03, H05, H07, H17, H18, H20, H26, H27, H34_a, R01, H36_sunset, K02, H34_b, H35 |

---

## A. Hai anh em và đồ vật (2 hình)

**K03. Hai anh em xem cuốn album**
✅ Kiểm tra: Hai trang album để trống trơn, không chữ, không hình. Thấy rõ mặt hai bé.
📎 Đính kèm: `nhân vật/Do-Xu01.webp`
```
(create file name: "K03") The boy and the little girl from the reference image sitting side by side on a wooden deck floor, a large open photo album lying across their laps, both album pages completely blank cream paper and clearly visible to the viewer, the boy pointing at a page and talking, the girl smiling and holding a corner of the album, three-quarter view facing right, full body, nothing cropped, isolated on a plain pure white background, no shadow, no text, exact same character design, clothes and art style as the attached reference image
```

**V01. Xe buýt để so chiều dài**
✅ Kiểm tra: Nhìn ngang hoàn toàn, trọn chiếc xe. Không chữ, không số, không người.
📎 Không đính kèm hình nào
```
(create file name: "V01") One simple full-size teal and cream city bus in exact flat side view facing left, whole bus inside the frame, windows empty, no people, no text, no numbers, no logos, isolated on a plain pure white background, no shadow, soft hand-painted children's book illustration, clean thin brown outlines, gentle watercolor shading
```

---

## B. Hình nội dung (35 hình)

**H01** · INTRO · *“Có cái vây nhọn hoắt đang rẽ nước”*
✅ Kiểm tra: Mặt biển ban ngày, đúng chiếc tàu ở tập 04. Mặt nước ở giữa trống, KHÔNG vẽ sẵn cái vây (Claude ghép).
📎 Đính kèm: `daiduong01/flow/H01.png`
```
(create file name: "H01") Wide 16:9 illustration, the same small white and teal research boat as in the attached reference image, seen closer on the left side, floating on a calm bright blue sea in the morning, light clouds, empty open water in the center and right of the frame, no shark, no fin, no animals, exact same boat design as the attached reference image, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H02** · S01 · *“Có cái bóng gì to quá kìa”*
✅ Kiểm tra: Chỉ là cái bóng mờ rất to, chưa thấy rõ đốm. Bí ẩn nhưng không ghê.
📎 Không đính kèm hình nào
```
(create file name: "H02") Wide 16:9 illustration, deep blue open water with soft light from above, the huge blurry dark silhouette of one whale shark approaching from far away in the hazy distance, broad flat head and tall tail just recognizable, no details, no spots visible yet, mysterious but not scary, a few tiny fish in front to show how enormous it is, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H03** · S01 · *“con cá lớn nhất thế giới đó!”*
✅ Kiểm tra: So với ảnh thật: đầu dẹt rộng, đốm trắng xếp hàng, đuôi dựng đứng. Nằm trọn trong khung, chừa trống phía dưới để đặt xe buýt so chiều dài.
📎 Đính kèm: `camap01/mau/nham-voi.jpg`
```
(create file name: "H03") Wide 16:9 illustration, use the attached real photo only as a reference for the exact body shape, proportions, fins and markings of the animal, redraw it as a painted illustration, do not copy the photo background, one enormous whale shark in full side view facing left in clear blue open water, broad flat head, wide mouth at the very front, dark blue-grey back with neat rows of white spots and pale lines, white belly, tall vertical tail fin, a few tiny fish beside it to show its size, whole animal inside the upper two thirds of the frame, empty plain blue water in the lower third, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H04** · S01 · *“Nó há miệng kìa!”*
✅ Kiểm tra: Miệng há rộng, bên trong tối nhưng không ghê, không răng nhọn. Có tép và trứng cá nhỏ xíu.
📎 Đính kèm: `camap01/mau/nham-voi.jpg`
```
(create file name: "H04") Wide 16:9 illustration, use the attached real photo only as a reference for the exact body shape, proportions, fins and markings of the animal, redraw it as a painted illustration, do not copy the photo background, one whale shark seen from the front at a three-quarter angle with its very wide mouth open, gently feeding on a cloud of tiny shrimp-like plankton and round fish eggs, no visible sharp teeth, small eyes at the sides of the head, five gill slits, peaceful mood, sunlit blue water, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H05** · S01 · *“Trên lưng nó có bao nhiêu là chấm trắng”*
✅ Kiểm tra: Chỉ thấy tấm lưng, đốm trắng tròn xếp hàng xen các vạch nhạt. Không có mắt, không có miệng.
📎 Đính kèm: `camap01/mau/nham-voi.jpg`
```
(create file name: "H05") Wide 16:9 illustration, use the attached real photo only as a reference for the exact body shape, proportions, fins and markings of the animal, redraw it as a painted illustration, do not copy the photo background, close-up of only the broad back of one whale shark filling the whole frame, dark blue-grey skin with many round white spots of slightly different sizes arranged in rows between thin pale lines, looking like a starry night sky, soft rippling light, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H06** · S02 · *“nằm gọn trên bàn tay luôn”*
✅ Kiểm tra: Chỉ có một bàn tay người lớn. Con cá nhỏ, hai vây lưng, mắt to.
📎 Đính kèm: `camap01/mau/long-den-ti-hon.jpg`
```
(create file name: "H06") Wide 16:9 illustration, use the attached real photo only as a reference for body shape and size, redraw it as a painted illustration of a healthy living animal, one tiny dwarf lanternshark with smooth dark brown skin, a large shiny eye and two small dorsal fins, floating just above one open adult human hand in dark blue water, the shark clearly shorter than the hand, only the hand and wrist visible, no face, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos
```

**H07** · S02 · *“có cái bụng biết phát sáng”*
✅ Kiểm tra: Bụng sáng xanh dịu, lưng tối. Không phát sáng cả con.
📎 Đính kèm: `camap01/mau/long-den-ti-hon.jpg`
```
(create file name: "H07") Wide 16:9 illustration, use the attached real photo only as a reference for the exact body shape, proportions, fins and markings of the animal, redraw it as a painted illustration, do not copy the photo background, very dark navy blue deep-sea water with no sunlight, three small lanternsharks with dark brown backs and large eyes swimming in side view facing left, only their bellies glowing with a soft even blue light, the backs staying dark, a very faint blue glow in the water far above, magical and quiet, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H08** · S02 · *“tên là cá mập cắt bánh”*
✅ Kiểm tra: Thân tròn như điếu xì gà, nâu, có vòng cổ sẫm, vây lưng nhỏ nằm gần đuôi, mắt xanh. Trông buồn cười, không ghê.
📎 Không đính kèm hình nào
```
(create file name: "H08") Wide 16:9 illustration, very dark navy blue deep-sea water with no sunlight, one small cookiecutter shark in full side view facing left, short cigar-shaped chocolate brown body, one dark band like a collar around the gill area, very short round snout, large green eyes, two tiny dorsal fins placed far back near the tail, broad paddle-like tail, thick lips slightly open, pale glowing belly, slightly funny expression, no wound, no blood, whole animal inside the frame, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H09** · S02 · *“để lại mấy vết tròn ở phía mũi tàu”*
✅ Kiểm tra: Chỉ thấy phần mũi tàu trơn, 3–4 vết tròn nhỏ, nông. Không cờ, không số, không có con cá.
📎 Không đính kèm hình nào
```
(create file name: "H09") Wide 16:9 illustration, very dark navy blue deep-sea water with no sunlight, close-up of the smooth rounded dark grey nose of a submarine seen from the side, facing left, three or four small shallow perfectly round bite marks on its rubber-like surface, each about the size of a cookie, slightly funny, no holes going through, no flags, no numbers, no weapons, no animals, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H10** · S03 · *“Nguyên bộ khung của cá mập không có một cái xương nào hết”*
✅ Kiểm tra: Thân cá mập trong mờ, thấy khung bên trong màu trắng xanh, KHÔNG có xương sườn dài như người.
📎 Không đính kèm hình nào
```
(create file name: "H10") Wide 16:9 illustration, an educational see-through view of one shark in full side view facing left on a plain deep blue background, the body outline transparent, the simple cartilage skeleton inside visible in pale bluish white: skull, jaws, one long flexible backbone and fin supports, only very short ribs, gentle and not scary, whole animal inside the frame, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H11** · S03 · *“Em thử bóp nhẹ cái vành tai của mình đi”*
✅ Kiểm tra: Chỉ thấy cái tai và hai ngón tay. KHÔNG thấy rõ mặt.
📎 Không đính kèm hình nào
```
(create file name: "H11") Wide 16:9 illustration, extreme close-up of one child's ear seen from the side, two small fingers gently bending the top of the ear, a little black hair around it, face not visible, gentle and playful, no pain, plain pale cream background, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos
```

**H12** · S03 · *“hàng phía trước đang dùng, mấy hàng phía sau nằm chờ sẵn”*
✅ Kiểm tra: Nhiều hàng răng xếp lớp vào trong. Không máu, không cả con cá mập.
📎 Không đính kèm hình nào
```
(create file name: "H12") Wide 16:9 illustration, an educational close-up of one clean shark lower jaw model on a plain pale cream background, front row of triangular white teeth standing upright, several more rows of replacement teeth lying folded behind it, one loose tooth lying in front, clean museum style, no blood, no whole shark, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H13** · S03 · *“hàng triệu cái vảy bé tí”*
✅ Kiểm tra: Vảy xếp lớp đều nhau, mỗi vảy có gờ dọc. Không giống vảy cá tròn thường.
📎 Không đính kèm hình nào
```
(create file name: "H13") Wide 16:9 illustration, a magnified view of shark skin filling the whole frame, hundreds of tiny overlapping tooth-shaped scales all pointing the same way to the right, each scale with three to five fine raised ridges, pale grey-blue color, soft light, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H14** · S04 · *“Hai con mắt nằm ở hai đầu cái búa”*
✅ Kiểm tra: So với ảnh thật: đầu ngang như cái búa, mắt ở hai đầu búa, vây lưng rất cao.
📎 Đính kèm: `camap01/mau/dau-bua.jpg`
```
(create file name: "H14") Wide 16:9 illustration, use the attached real photo only as a reference for the exact body shape, proportions, fins and markings of the animal, redraw it as a painted illustration, do not copy the photo background, one great hammerhead shark in clear blue water seen from the front at a three-quarter angle so that the whole wide T-shaped head is visible, one eye at each end of the hammer, very tall curved dorsal fin, grey-brown back, white belly, mouth closed, calm, whole animal inside the frame, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H15** · S04 · *“có hai con mắt ló lên khỏi lớp cát kìa”*
✅ Kiểm tra: Thấy lờ mờ hình cá đuối dưới lớp cát, chỉ lòi hai mắt. Đầu búa bơi sát phía trên, chưa đụng tới.
📎 Đính kèm: `camap01/mau/dau-bua.jpg`
```
(create file name: "H15") Wide 16:9 illustration, use the attached real photo only as a reference for the exact body shape, proportions, fins and markings of the animal, redraw it as a painted illustration, do not copy the photo background, a great hammerhead shark gliding low over a flat sandy sea floor, its wide head just above the sand, a stingray almost completely buried in the sand below it with only its two eyes and faint outline visible, no attack, no blood, playful hide and seek feeling, sunlit shallow water, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H16** · S04 · *“mùi loãng cỡ một giọt trong cái hồ bơi nhỏ”*
✅ Kiểm tra: Hồ bơi nhỏ, nước trong. Chỉ một giọt đỏ đang rơi, nước KHÔNG bị nhuộm đỏ. Không có người.
📎 Không đính kèm hình nào
```
(create file name: "H16") Wide 16:9 illustration, a small clean rectangular backyard swimming pool with clear turquoise water seen from a high three-quarter angle, one single tiny round red drop falling just above the center of the water, the water completely clear and not red, small ripple rings, simple educational scene, no animals, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H17** · S04 · *“Em nhìn xem nó đang ngậm cái gì trong miệng kìa?”*
✅ Kiểm tra: Đầu tròn như cái xẻng, KHÔNG phải đầu búa ngang. Có cỏ biển dài, ngậm một cọng cỏ.
📎 Đính kèm: `camap01/mau/dau-xeng.jpg`
```
(create file name: "H17") Wide 16:9 illustration, use the attached real photo only as a reference for the exact body shape, proportions, fins and markings of the animal, redraw it as a painted illustration, do not copy the photo background, one small bonnethead shark swimming through a green seagrass meadow, smooth rounded shovel-shaped head clearly different from a wide hammer, grey-brown back, pale belly, a single blade of seagrass in its mouth, funny gentle mood, bright shallow water, whole animal inside the frame, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H18** · S05 · *“bên trong có em bé đang quẫy cái đuôi”*
✅ Kiểm tra: Vỏ nâu vàng trong mờ, thấy em bé và túi lòng đỏ tròn. Dễ thương, không ghê.
📎 Đính kèm: `camap01/mau/trung-ca-map.jpg`
```
(create file name: "H18") Wide 16:9 illustration, use the attached real photo only as a reference for the shape of the egg case, redraw it as a painted illustration, one single leathery amber-brown bamboo shark egg case resting among green seagrass, soft light shining through it from behind, inside a cute tiny baby shark with small dark bands curled beside a round yellow yolk, its tail bent as if moving, gentle warm mood, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H19** · S05 · *“Em bé nằm im re luôn rồi”*
✅ Kiểm tra: Cá lớn chỉ là bóng mờ phía sau. Em bé trong trứng cuộn tròn.
📎 Đính kèm: `H18.png` (bản đã chọn)
```
(create file name: "H19") Wide 16:9 illustration, the same egg case and the same baby shark as in the attached reference image, now the baby is curled up tightly and completely still, the dark soft silhouette of one large fish passing in the blurry blue water behind, slightly tense but not scary, dimmer light, green seagrass around, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H20** · S05 · *“Cá mập mà biết đi bộ trên đá luôn!”*
✅ Kiểm tra: So với ảnh thật: đốm đen to sau vây ngực, thân dài mảnh. Nằm trên đá san hô ướt, người cá ló khỏi mặt nước.
📎 Đính kèm: `camap01/mau/ca-map-di-bo.jpg`
```
(create file name: "H20") Wide 16:9 illustration, use the attached real photo only as a reference for the exact body shape, proportions, fins and markings of the animal, redraw it as a painted illustration, do not copy the photo background, one small epaulette shark at low tide crawling over wet exposed coral rock between two shallow tide pools, propped up on its paired fins like short legs, slender cream body with many brown spots and one large black spot with a white ring behind each front fin, long tail, bright morning light, cute determined mood, whole animal inside the frame, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H21** · S06 · *“Bạn kia sao bơi chậm rì vậy”*
✅ Kiểm tra: Thân to nặng, mõm tù, vây lưng rất nhỏ. Phía trên là lớp băng.
📎 Đính kèm: `camap01/mau/greenland.jpg`
```
(create file name: "H21") Wide 16:9 illustration, use the attached real photo only as a reference for the exact body shape, proportions, fins and markings of the animal, redraw it as a painted illustration, do not copy the photo background, one very old Greenland shark swimming slowly under a ceiling of pale blue sea ice, heavy cylindrical mottled grey-brown body, short rounded snout, small eyes, very small dorsal fins, dim cold blue-green light, calm and wise mood, full side view facing left, whole animal inside the frame, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H22** · S06 · *“trên mặt biển chỉ có mấy chiếc tàu gỗ chạy bằng buồm thôi”*
✅ Kiểm tra: Tàu buồm gỗ xưa ở trên, cá mập con ở dưới. Tàu không cờ.
📎 Đính kèm: `camap01/mau/greenland.jpg`
```
(create file name: "H22") Wide 16:9 illustration, use the attached real photo only as a reference for the exact body shape, proportions, fins and markings of the animal, redraw it as a painted illustration, do not copy the photo background, a split view of a cold northern sea three hundred years ago, above the water one old wooden sailing ship with plain cream sails and no flags sailing far away between small icebergs, below the water one small young Greenland shark swimming alone, quiet storybook mood, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H23** · S06 · *“từ hồi trên bờ còn chưa có một cái cây nào”*
✅ Kiểm tra: Trên bờ chỉ có rêu và cây thấp lè tè, KHÔNG có cây to. Cá dưới nước nhỏ, dáng đơn giản, không giống cá mập trắng.
📎 Không đính kèm hình nào
```
(create file name: "H23") Wide 16:9 illustration, a split view of an ancient shoreline more than 400 million years ago, above the water a bare rocky coast with only low green moss-like plants a few centimeters tall, absolutely no trees and no bushes, below the water one small slender primitive shark-like fish with a simple streamlined body swimming near the sea floor with a few sea lilies and trilobites, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H24** · S06 · *“Mấy con khủng long này cũng ra đời sau cá mập”*
✅ Kiểm tra: Khủng long đứng trên bờ, cá mập nhỏ bơi dưới nước. Không con nào tấn công con nào.
📎 Không đính kèm hình nào
```
(create file name: "H24") Wide 16:9 illustration, a split view of a prehistoric coast, on the beach one calm long-necked sauropod dinosaur looking at the sea with fern trees behind it, below the water surface one small ancient shark swimming peacefully, wide space between them, gentle mood, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H25** · S06 · *“nó to hơn cả bàn tay em nữa nè!”*
✅ Kiểm tra: Chiếc răng tam giác to hơn bàn tay em bé. Chỉ có bàn tay, không có mặt.
📎 Không đính kèm hình nào
```
(create file name: "H25") Wide 16:9 illustration, a size comparison on a plain pale cream background, one huge fossil megalodon tooth, thick triangular shape with fine saw-like edges, dark grey blade and lighter brown root, lying next to one small open child's hand, the tooth clearly longer than the hand, soft shadow, only the hand and wrist visible, no face, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos
```

**H26** · S06 · *“nó có thể dài tới hai mươi bốn mét”*
✅ Kiểm tra: Thân THON DÀI, không mập ú như cá mập trắng. Miệng khép. Chừa trống phía dưới để đặt hai xe buýt so chiều dài.
📎 Không đính kèm hình nào
```
(create file name: "H26") Wide 16:9 illustration, one gigantic extinct megalodon shark in full side view facing left in an ancient blue ocean, long slender streamlined body like a giant lemon shark rather than a stocky great white, grey-bronze back, pale belly, mouth closed, a small group of ancient dolphins far away to show its enormous size, majestic and calm, whole animal inside the upper two thirds of the frame, empty plain blue water in the lower third, no attack, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H27** · S07 · *“Cá mập trắng! Nhìn vừa to vừa khỏe luôn”*
✅ Kiểm tra: Miệng khép gần hết, trông bình thản, không nhe răng, không máu.
📎 Đính kèm: `camap01/mau/ca-map-trang.jpg`
```
(create file name: "H27") Wide 16:9 illustration, use the attached real photo only as a reference for the exact body shape, proportions, fins and markings of the animal, redraw it as a painted illustration, do not copy the photo background, one great white shark cruising calmly in clear blue-green water with soft sun rays, full side view facing left, grey back, white belly, conical snout, black eye, mouth almost closed, peaceful and powerful, no blood, no prey, whole animal inside the frame, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H28** · S07 · *“Hai cái bóng đen này, cái nào là hải cẩu”*
✅ Kiểm tra: Nhìn từ dưới lên. Hai bóng đen cạnh nhau, giống nhau tới mức khó phân biệt: người nằm trên ván và hải cẩu. Không thấy cá mập.
📎 Không đính kèm hình nào
```
(create file name: "H28") Wide 16:9 illustration, view from deep below looking straight up at the bright rippling sea surface, two dark silhouettes floating side by side with a wide gap: on the left a surfer lying on a surfboard paddling with both arms, on the right a seal with its flippers spread, both shapes similar in size, no shark, no danger, slightly blurry and almost without color, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos
```

**H29** · S07 · *“cả thế giới hơn tám tỉ người”*
✅ Kiểm tra: Trái đất tròn, nhiều biển xanh. Không chữ, không đường biên giới. Chừa trống bên phải để hiện con số.
📎 Không đính kèm hình nào
```
(create file name: "H29") Wide 16:9 illustration, one round planet Earth with large blue oceans and simple green and sand-colored continents, placed in the left half of the frame, soft white clouds, on a plain deep navy background with a few small stars, no country borders, wide empty space on the right half, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H30** · S07 · *“ở trên bờ xây lâu đài cát”*
✅ Kiểm tra: Có chòi cứu hộ, chú cứu hộ, một lâu đài cát ở phía trước. Cờ trơn một màu. Người ở xa, nhỏ.
📎 Không đính kèm hình nào
```
(create file name: "H30") Wide 16:9 illustration, a sunny family beach with a tall wooden lifeguard tower, one adult lifeguard with a red rescue float watching the water, a few small distant families in modest swimwear playing in shallow water close to shore, two plain single-color flags, one big sandcastle with a small bucket in the foreground on dry sand, gentle waves, safe cheerful mood, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos
```

**H31** · S08 · *“Cái gì giăng dài như tấm rèm kia vậy”*
✅ Kiểm tra: Buồn nhưng nhẹ nhàng. Không máu, không cá chết.
📎 Không đính kèm hình nào
```
(create file name: "H31") Wide 16:9 illustration, a huge fishing net hanging like a curtain in dim blue water on the left, one lone shark swimming away in the distance on the right, a small fishing boat silhouette on the surface far above, quiet sad mood, no blood, no dead animals, no injured animals, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H32** · S08 · *“nhờ có cá mập hổ đi tuần”*
✅ Kiểm tra: Cá mập hổ có vằn dọc thân, ở xa. Bò biển (đuôi như cá voi) ở gần, đang rời đi. Không rượt cắn.
📎 Không đính kèm hình nào
```
(create file name: "H32") Wide 16:9 illustration, a wide lush green seagrass meadow in clear shallow water, one tiger shark with faint vertical stripes and a blunt wide snout patrolling calmly in the distance, two dugongs with whale-like forked tails moving away in the foreground, many tiny young fish hiding in the grass, balanced healthy ocean, no attack, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H33** · S08 · *“Có nơi đã cấm bắt cá mập rồi”*
✅ Kiểm tra: Rạn san hô khỏe, nhiều cá nhỏ, hai ba con cá mập rạn bơi thong thả. Không lưới, không tàu.
📎 Không đính kèm hình nào
```
(create file name: "H33") Wide 16:9 illustration, a bright healthy protected coral reef full of small colorful fish, two or three slender grey reef sharks with closed mouths swimming calmly above the corals, warm sunbeams, hopeful peaceful mood, no nets, no boats, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H34** · OUTRO · *“Còn chỗ trống ở giữa, em dán hình Cá Mập sắt vào nha”*
✅ Kiểm tra: Có đủ: nhám voi, đầu búa, cá mập trắng, đầu xẻng, cá mập đốm đi bộ. Mỗi con đúng dáng, không con nào cắn con nào.
📎 Đính kèm: `camap01/mau/nham-voi.jpg` và `camap01/mau/dau-bua.jpg`
```
(create file name: "H34") Wide 16:9 illustration, a warm family-portrait style scene of different shark species swimming peacefully together in sunlit blue water, one huge whale shark with white spots at the back, one great hammerhead, one great white shark with closed mouth, one small bonnethead with a rounded shovel-shaped head, one small spotted epaulette shark near the sandy bottom, use the attached photos only as references for the body shape of the whale shark and the hammerhead, correct relative sizes, friendly mood, empty space in the center of the frame, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

**H35** · OUTRO · *“Tại bạn cá ngựa là một trong những con cá bơi chậm nhất thế giới”*
✅ Kiểm tra: Một con cá ngựa, đuôi quấn cọng cỏ. Trông thong thả, buồn cười.
📎 Không đính kèm hình nào
```
(create file name: "H35") Wide 16:9 illustration, one small yellow-brown seahorse floating upright in the left half of the frame, its curled tail holding on to a single blade of green seagrass, tiny transparent dorsal fin, calm unhurried and slightly funny expression, soft sunlit shallow water, wide empty water on the right, soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos, no people
```

---

## C. Ghi chú cho lúc dựng

- **Đổi hình đúng câu:** hình đổi tại câu đầu tiên nằm dưới dòng 🎥 trong kịch bản.
- **Tên em đặt:** mỗi lần em đặt tên, một tấm thẻ tên hiện cạnh con vật. Tới OUTRO các thẻ này nằm trong album.
- **V01_a, V01_b (cùng từ một hình V01):** V01_a = một xe, đặt dưới H03; V01_b = hai xe nối đuôi, đặt dưới H26. Mỗi xe tính 12 m, nên thân cá nhám voi (12,65 m) dài bằng 1,05 lần V01_a, thân Megalodon (24,3 m) dài bằng 1,01 lần V01_b.
- **H34_a, H34_b (cùng từ một hình H34):** H34_a = ghép R01 vào giữa; H34_b = không có R01, giữa hình là khung ảnh có dấu hỏi. Dựng thành hai file riêng, không ghi đè H34.
- **H36_sunset → K02:** K02 ghép trên chính nền H36_sunset, chuyển mờ 1,2 giây, cái vây giữ nguyên vị trí.
- **H05:** các đốm trắng sáng lên rồi nối thành chòm sao.
- **H12:** một chiếc răng rụng, chiếc sau nhích lên. **H16:** giọt đỏ rơi xuống rồi tan hẳn.
- **H28:** sau câu trả lời, viền sáng chỉ ra người bên trái, hải cẩu bên phải.
- **H29:** con số 65 hiện bên phải khi anh đọc tới.
- **Ảnh thật chiếu thẳng** (nếu dùng) thì ghi nguồn theo `camap01/mau/NGUON.txt`.
