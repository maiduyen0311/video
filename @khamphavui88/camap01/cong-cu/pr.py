import re
KB=open('kich-ban/sinh-vat/tap05-ca-map.md',encoding='utf8').read()
ST="soft hand-painted children's nature book illustration, clean thin brown outlines, gentle watercolor shading, cohesive palette of ocean blue, teal and warm sand, scientifically accurate animals, no text, no labels, no logos"
NP=", no people"
SP="calm empty space in the lower right corner, "
DK="very dark navy blue deep-sea water with no sunlight, "
RF="use the attached real photo only as a reference for the exact body shape, proportions, fins and markings of the animal, redraw it as a painted illustration, do not copy the photo background, "
M="camap01/mau/"
A=[
("K03","Hai anh em xem cuốn album","nhân vật/Do-Xu01.webp","Hai trang album để trống trơn, không chữ, không hình. Thấy rõ mặt hai bé.",
 "The boy and the little girl from the reference image sitting side by side on a wooden deck floor, a large open photo album lying across their laps, both album pages completely blank cream paper and clearly visible to the viewer, the boy pointing at a page and talking, the girl smiling and holding a corner of the album, three-quarter view facing right, full body, nothing cropped, isolated on a plain pure white background, no shadow, no text, exact same character design, clothes and art style as the attached reference image"),
("R05","Cá Mập sắt cầm máy ảnh","daiduong01/flow/R01.png","Máy ảnh kẹp trong tay máy, không ngậm trong miệng. Đúng màu và số bộ phận như R01.",
 "The same robot from the reference image in side view facing right, holding a small simple waterproof camera in its mechanical arm and not in its mouth, happy curious lens eyes, mouth closed and smiling with no teeth, whole robot inside the frame, isolated on a plain pure white background, no shadow, no text, no logo on the camera, exact same robot design, colors and art style as the attached reference image"),
("R06","Cá Mập sắt buồn buồn","daiduong01/flow/R01.png","Mắt cụp, vây rũ, vẫn dễ thương. Không có nước mắt.",
 "The same robot from the reference image in side view facing right, looking a little sad and shy, lens eyes half closed and looking down, dorsal fin and side fins slightly drooping, mechanical arm folded, mouth closed with no teeth, no tears, whole robot inside the frame, isolated on a plain pure white background, no shadow, no text, exact same robot design, colors and art style as the attached reference image"),
]
# mã, đoạn, câu, kiểm tra, đính kèm, prompt, có người?
H=[
("H01","INTRO","Có một cái vây nhọn nhọn đang rẽ nước","Mặt biển ban ngày, đúng chiếc tàu ở tập 04. Mặt nước ở giữa trống, KHÔNG vẽ sẵn cái vây (Claude ghép).","daiduong01/flow/H01.png",
 "the same small white and teal research boat as in the attached reference image, seen closer on the left side, floating on a calm bright blue sea in the morning, light clouds, empty open water in the center and right of the frame, no shark, no fin, no animals, exact same boat design as the attached reference image, ",0),
("H02","S01","Tổ tiên cá mập còn có trước cả cái cây!","Trên bờ chỉ có rêu và cây thấp lè tè, KHÔNG có cây to. Cá dưới nước nhỏ, dáng đơn giản, không giống cá mập trắng.","",
 "a split view of an ancient shoreline more than 400 million years ago, above the water a bare rocky coast with only low green moss-like plants a few centimeters tall, absolutely no trees and no bushes, below the water one small slender primitive shark-like fish with a simple streamlined body swimming near the sea floor with a few sea lilies and trilobites, ",0),
("H03","S01","Khủng long mình thấy xưa lắm rồi đúng không?","Khủng long đứng trên bờ, cá mập nhỏ bơi dưới nước. Không con nào tấn công con nào.","",
 "a split view of a prehistoric coast, on the beach one calm long-necked sauropod dinosaur looking at the sea with fern trees behind it, below the water surface one small ancient shark swimming peacefully, wide space between them, gentle mood, ",0),
("H04","S02","nguyên cả bộ khung trong người đều làm bằng sụn","Thân cá mập trong mờ, thấy khung bên trong màu trắng xanh, KHÔNG có xương sườn dài như người.","",
 "an educational see-through view of one shark in full side view facing left on a plain deep blue background, the body outline transparent, the simple cartilage skeleton inside visible in pale bluish white: skull, jaws, one long flexible backbone and fin supports, only very short ribs, gentle and not scary, whole animal inside the frame, ",0),
("H05","S02","có mấy hàng răng xếp sẵn phía sau","Nhiều hàng răng xếp lớp vào trong. Không máu, không cả con cá mập.","",
 "an educational close-up of one clean shark lower jaw model on a plain pale cream background, front row of triangular white teeth standing upright, several more rows of replacement teeth lying folded behind it, one loose tooth lying in front, clean museum style, no blood, no whole shark, ",0),
("H06","S02","là hàng triệu cái vảy tí hon","Vảy xếp lớp đều nhau, mỗi vảy có gờ dọc. Không giống vảy cá tròn thường.","",
 "a magnified view of shark skin filling the whole frame, hundreds of tiny overlapping tooth-shaped scales all pointing the same way to the right, each scale with three to five fine raised ridges, pale grey-blue color, soft light, ",0),
("H07","S03","Đây là cá nhám voi, con cá lớn nhất thế giới đó!","So với ảnh thật: đầu dẹt rộng, đốm trắng xếp hàng, đuôi dựng đứng. Nằm trọn trong khung.",M+"nham-voi.jpg",
 RF+"one enormous whale shark in full side view facing left in clear blue open water, broad flat head, wide mouth at the very front, dark blue-grey back with neat rows of white spots and pale lines, white belly, tall vertical tail fin, a few tiny fish beside it to show its size, whole animal inside the frame, "+SP,0),
("H08","S03","Nó cứ há miệng ra mà bơi, nước vô rồi nước ra","Miệng há rộng, bên trong tối nhưng không ghê, không răng nhọn. Có tép và trứng cá nhỏ xíu.",M+"nham-voi.jpg",
 RF+"one whale shark seen from the front at a three-quarter angle with its very wide mouth open, gently feeding on a cloud of tiny shrimp-like plankton and round fish eggs, no visible sharp teeth, small eyes at the sides of the head, five gill slits, peaceful mood, sunlit blue water, ",0),
("H09","S04","nằm gọn trên bàn tay người lớn","Chỉ có một bàn tay người lớn. Con cá nhỏ, hai vây lưng, mắt to.",M+"long-den-ti-hon.jpg",
 "use the attached real photo only as a reference for body shape and size, redraw it as a painted illustration of a healthy living animal, one tiny dwarf lanternshark with smooth dark brown skin, a large shiny eye and two small dorsal fins, floating just above one open adult human hand in dark blue water, the shark clearly shorter than the hand, only the hand and wrist visible, no face, ",1),
("H10","S04","có cái bụng biết phát sáng","Bụng sáng xanh dịu, lưng tối. Không phát sáng cả con.",M+"long-den-ti-hon.jpg",
 RF+DK+"three small lanternsharks with dark brown backs and large eyes swimming in side view facing left, only their bellies glowing with a soft even blue light, the backs staying dark, a very faint blue glow in the water far above, magical and quiet, "+SP,0),
("H11","S04","tên là cá mập cắt bánh","Thân tròn như điếu xì gà, nâu, có vòng cổ sẫm, vây lưng nhỏ nằm gần đuôi, mắt xanh. Trông buồn cười, không ghê.","",
 DK+"one small cookiecutter shark in full side view facing left, short cigar-shaped chocolate brown body, one dark band like a collar around the gill area, very short round snout, large green eyes, two tiny dorsal fins placed far back near the tail, broad paddle-like tail, thick lips slightly open, pale glowing belly, slightly funny expression, no wound, no blood, whole animal inside the frame, "+SP,0),
("H12","S05","Đó là cá mập đầu búa!","So với ảnh thật: đầu ngang như cái búa, mắt ở hai đầu búa, vây lưng rất cao.",M+"dau-bua.jpg",
 RF+"one great hammerhead shark in clear blue water seen from the front at a three-quarter angle so that the whole wide T-shaped head is visible, one eye at each end of the hammer, very tall curved dorsal fin, grey-brown back, white belly, mouth closed, calm, whole animal inside the frame, "+SP,0),
("H13","S05","Bạn cá đuối trốn dưới cát, nằm im re","Thấy lờ mờ hình cá đuối dưới lớp cát, chỉ lòi hai mắt. Đầu búa bơi sát phía trên, chưa đụng tới.",M+"dau-bua.jpg",
 RF+"a great hammerhead shark gliding low over a flat sandy sea floor, its wide head just above the sand, a stingray almost completely buried in the sand below it with only its two eyes and faint outline visible, no attack, no blood, playful hide and seek feeling, sunlit shallow water, ",0),
("H14","S05","Bạn này biết ăn rau!","Đầu tròn như cái xẻng, KHÔNG phải đầu búa ngang. Có cỏ biển dài, ngậm một cọng cỏ.",M+"dau-xeng.jpg",
 RF+"one small bonnethead shark swimming through a green seagrass meadow, smooth rounded shovel-shaped head clearly different from a wide hammer, grey-brown back, pale belly, a single blade of seagrass in its mouth, funny gentle mood, bright shallow water, whole animal inside the frame, "+SP,0),
("H15","S06","Rọi đèn vô thì thấy bên trong có cái gì đang ngọ nguậy","Vỏ nâu vàng trong mờ, thấy em bé và túi lòng đỏ tròn. Dễ thương, không ghê.",M+"trung-ca-map.jpg",
 "use the attached real photo only as a reference for the shape of the egg case, redraw it as a painted illustration, one single leathery amber-brown bamboo shark egg case resting among green seagrass, soft light shining through it from behind, inside a cute tiny baby shark with small dark bands curled beside a round yellow yolk, its tail bent as if moving, gentle warm mood, ",0),
("H16","S06","có một con cá lớn đang bơi tới","Cá lớn chỉ là bóng mờ phía sau. Em bé trong trứng cuộn tròn.","H15.png (bản đã chọn)",
 "the same egg case and the same baby shark as in the attached reference image, now the baby is curled up tightly and completely still, the dark soft silhouette of one large fish passing in the blurry blue water behind, slightly tense but not scary, dimmer light, green seagrass around, ",0),
("H17","S06","Bạn ấy chống mấy cái vây xuống, rồi đi bộ!","So với ảnh thật: đốm đen to sau vây ngực, thân dài mảnh. Nằm trên đá san hô ướt, người cá ló khỏi mặt nước.",M+"ca-map-di-bo.jpg",
 RF+"one small epaulette shark at low tide crawling over wet exposed coral rock between two shallow tide pools, propped up on its paired fins like short legs, slender cream body with many brown spots and one large black spot with a white ring behind each front fin, long tail, bright morning light, cute determined mood, whole animal inside the frame, ",0),
("H18","S07","dưới lớp băng có một cụ đang bơi chậm rì","Thân to nặng, mõm tù, vây lưng rất nhỏ. Phía trên là lớp băng.",M+"greenland.jpg",
 RF+"one very old Greenland shark swimming slowly under a ceiling of pale blue sea ice, heavy cylindrical mottled grey-brown body, short rounded snout, small eyes, very small dorsal fins, dim cold blue-green light, calm and wise mood, full side view facing left, whole animal inside the frame, "+SP,0),
("H19","S07","lúc cụ còn nhỏ xíu, thì nước mình chưa có ông vua nhà Nguyễn nào","Tàu buồm gỗ xưa ở trên, cá mập con ở dưới. Tàu không cờ.",M+"greenland.jpg",
 RF+"a split view of a cold northern sea three hundred years ago, above the water one old wooden sailing ship with plain cream sails and no flags sailing far away between small icebergs, below the water one small young Greenland shark swimming alone, quiet storybook mood, ",0),
("H20","S07","Mà chiếc răng này dài tới mười tám phân","Chiếc răng tam giác to hơn bàn tay em bé. Chỉ có bàn tay, không có mặt.","",
 "a size comparison on a plain pale cream background, one huge fossil megalodon tooth, thick triangular shape with fine saw-like edges, dark grey blade and lighter brown root, lying next to one small open child's hand, the tooth clearly longer than the hand, soft shadow, only the hand and wrist visible, no face, ",1),
("H21","S07","nó có thể dài tới hai mươi bốn mét!","Thân THON DÀI, không mập ú như cá mập trắng. Miệng khép.","",
 "one gigantic extinct megalodon shark in full side view facing left in an ancient blue ocean, long slender streamlined body like a giant lemon shark rather than a stocky great white, grey-bronze back, pale belly, mouth closed, a small group of ancient dolphins far away to show its enormous size, majestic and calm, whole animal inside the frame, no attack, ",0),
("H22","S08","Cá mập trắng. To, khỏe, và phải bơi hoài không nghỉ","Miệng khép gần hết, trông bình thản, không nhe răng, không máu.",M+"ca-map-trang.jpg",
 RF+"one great white shark cruising calmly in clear blue-green water with soft sun rays, full side view facing left, grey back, white belly, conical snout, black eye, mouth almost closed, peaceful and powerful, no blood, no prey, whole animal inside the frame, "+SP,0),
("H23","S08","chỉ là hai cái bóng đen, khó mà phân biệt","Nhìn từ dưới lên. Hai bóng đen cạnh nhau: người nằm trên ván và hải cẩu. Không thấy cá mập.","",
 "view from deep below looking straight up at the bright rippling sea surface, two dark silhouettes floating side by side with a wide gap: on the left a surfer lying on a surfboard paddling with both arms, on the right a seal with its flippers spread, both shapes similar in size, no shark, no danger, slightly blurry and almost without color, ",1),
("H24","S08","Đi biển thì tắm chỗ có chú cứu hộ","Có chòi cứu hộ, phao, vài người tắm gần bờ. Cờ trơn một màu, không hình không chữ.","",
 "a sunny family beach with a tall wooden lifeguard tower, one adult lifeguard with a red rescue float watching the water, a few small distant families in modest swimwear playing in shallow water close to shore, two plain single-color flags, gentle waves, safe cheerful mood, ",1),
("H25","S09","con người đánh bắt làm chết ít nhất khoảng tám chục triệu con cá mập","Buồn nhưng nhẹ nhàng. Không máu, không cá chết.","",
 "a huge fishing net hanging like a curtain in dim blue water on the left, one lone shark swimming away in the distance on the right, a small fishing boat silhouette on the surface far above, quiet sad mood, no blood, no dead animals, no injured animals, ",0),
("H26","S09","có cá mập hổ đi tuần, nên mấy bạn bò biển không dám đứng ăn hoài một chỗ","Cá mập hổ có vằn dọc thân, ở xa. Bò biển (đuôi như cá voi) ở gần, đang rời đi. Không rượt cắn.","",
 "a wide lush green seagrass meadow in clear shallow water, one tiger shark with faint vertical stripes and a blunt wide snout patrolling calmly in the distance, two dugongs with whale-like forked tails moving away in the foreground, many tiny young fish hiding in the grass, balanced healthy ocean, no attack, ",0),
("H27","OUTRO","mỗi bạn là một câu chuyện khác nhau","Có đủ: nhám voi, đầu búa, cá mập trắng, đầu xẻng, cá mập đốm đi bộ. Mỗi con đúng dáng, không con nào cắn con nào.",M+"nham-voi.jpg và "+M+"dau-bua.jpg",
 "a warm family-portrait style scene of different shark species swimming peacefully together in sunlit blue water, one huge whale shark with white spots at the back, one great hammerhead, one great white shark with closed mouth, one small bonnethead with a rounded shovel-shaped head, one small spotted epaulette shark near the sandy bottom, use the attached photos only as references for the body shape of the whale shark and the hammerhead, correct relative sizes, friendly mood, empty space in the center of the frame, ",0),
("H28","OUTRO","bạn cá ngựa là một trong những con cá bơi chậm nhất thế giới mà","Một con cá ngựa, đuôi quấn cọng cỏ. Trông thong thả, buồn cười.","",
 "one small yellow-brown seahorse floating upright in the left half of the frame, its curled tail holding on to a single blade of green seagrass, tiny transparent dorsal fin, calm unhurried and slightly funny expression, soft sunlit shallow water, wide empty water on the right, ",0),
]
o=["""# Tập 05 Cá mập: prompt vẽ hình bằng Flow

Khớp với kịch bản `tap05-ca-map.md`. Flow chỉ vẽ **ảnh tĩnh**. Chuyển động, chữ, con số và cuốn album do Claude thêm lúc dựng.

**Tổng cộng 31 hình:** 28 hình nội dung (H01–H28), 1 hình Đô Xu (K03), 2 hình Cá Mập sắt mới (R05–R06).
**Dùng lại, không cần vẽ:** `daiduong01/flow/` R01, R02, R04 (Cá Mập sắt), K02 (hai anh em ở lan can), H05 (tàu ngầm, đoạn S04).

## Quy tắc chung

- **Thư mục lưu:** `Video/@khamphavui88/camap01/flow/`, tên file theo mã (`H01.png`, `K03.png`).
- **Khổ hình:** tất cả khổ ngang 16:9. K và R nền trắng trơn để tách nền.
- **Hình mẫu:** xem dòng 📎 ở từng prompt. Ảnh thật của các loài khó vẽ đã để sẵn trong `camap01/mau/`, đính kèm vào để Flow không vẽ sai dáng.
- **Thứ tự vẽ:** H15 trước, chọn xong mới vẽ H16.
- **Nên vẽ thử trước 4 hình** H07, H12, H14, R05 để chốt nét vẽ.

**3 chốt kiểm tra mọi hình:**
1. Không có chữ, số, logo.
2. Cá mập **hiền, không máu, không cảnh cắn nhau**.
3. Cá Mập sắt **không nằm sẵn** trong hình H. Claude ghép vào lúc dựng.

---

## A. Đô Xu và Cá Mập sắt (3 hình)
"""]
for c,t,k,ck,p in A: o.append(f'**{c}. {t}**\n📎 Đính kèm: `{k}`\n✅ Kiểm tra: {ck}\n```\n(create file name: "{c}") {p}\n```\n')
o.append("---\n\n## B. Hình nội dung (28 hình)\n\n**Thứ tự xuất hiện trong video:**\n\n| Đoạn | Hình |\n|---|---|")
sec=dict((a,b) for a,b in re.findall(r'^## (\w+) \| (.+)$',KB,re.M)); 
for s,t in sec.items(): o.append(f"| {s} · {t} | {', '.join(h[0] for h in H if h[1]==s)} |")
o.append("")
for c,s,q,ck,k,p,ng in H:
    body=KB.split(f"## {s} |")[1].split("\n---")[0]
    if q not in body: print("KHONG KHOP CAU",c,q)
    if c not in body: print("KHONG CO MA",c,s)
    kk=" và ".join(f"`{x}`" for x in k.split(" và ")) if k else ""
    if k.startswith("H15"): kk="`H15.png` (bản đã chọn)"
    o.append(f'**{c}** · {s} · *“{q}”*\n✅ Kiểm tra: {ck}\n📎 '+(f"Đính kèm: {kk}" if k else "Không đính kèm hình nào")+f'\n```\n(create file name: "{c}") Wide 16:9 illustration, {p}{ST}{"" if ng else NP}\n```\n')
o.append("""---

## C. Ghi chú cho lúc dựng

- **Chừa chỗ ghép Cá Mập sắt:** H07, H10, H11, H12, H14, H18, H22 đã dặn chừa góc dưới bên phải. H27 chừa giữa hình để ghép Cá Mập sắt vào cùng họ hàng.
- **H01:** cái vây cắt từ R01, rẽ nước chạy tới, rồi mới hiện cả con. Cuối tập dùng lại.
- **Cuốn album:** mỗi lần gặp một loài thì có tiếng chụp hình, tấm hình viền trắng bay vô album. Trang album trong K03 để trống để dán hình lên.
- **Làm lúc dựng, không cần Flow:** dòng thời gian cá mập, cái cây, khủng long; hồ bơi với một giọt màu; vòng tầm nhìn quanh đầu búa; so chiều dài nhám voi với xe buýt; ô số 65 vụ.
- **Ảnh thật chiếu thẳng** (nếu dùng) thì ghi nguồn theo `camap01/mau/NGUON.txt`.
""")
open('kich-ban/sinh-vat/tap05-flow-prompts.md','w',encoding='utf8').write("\n".join(o))
import os
for x in A: assert os.path.exists(x[2]) or os.path.exists('../'+x[2]),x[2]
for x in H:
    for f in x[4].split(" và "):
        if f and not f.startswith("H15"): assert os.path.exists(f),f
print(len(A),len(H),"ok")
