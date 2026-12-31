import re,os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pr.py'),encoding='utf8').read()
g={};exec(src[:src.index('o=["""')],g)          # lấy lại các prompt cũ còn dùng được
OLD={h[0]:h for h in g['H']};ST,NP,SP,DK,RF,M=(g[k] for k in ('ST','NP','SP','DK','RF','M'))
KB=open('kich-ban/sinh-vat/tap05-ca-map.md',encoding='utf8').read()
def cu(new,old,q,ck=None,rep=()):
    h=OLD[old];p=h[5]
    for a,b in rep: assert a in p,(new,a);p=p.replace(a,b)
    return (new,q,ck or h[3],h[4],p.replace(SP,""),h[6])
H=[
cu("H01","H01","Có cái vây nhọn hoắt đang rẽ nước"),
("H02","Có cái bóng gì to quá kìa","Chỉ là cái bóng mờ rất to, chưa thấy rõ đốm. Bí ẩn nhưng không ghê.","",
 "deep blue open water with soft light from above, the huge blurry dark silhouette of one whale shark approaching from far away in the hazy distance, broad flat head and tall tail just recognizable, no details, no spots visible yet, mysterious but not scary, a few tiny fish in front to show how enormous it is, ",0),
cu("H03","H07","con cá lớn nhất thế giới đó!","So với ảnh thật: đầu dẹt rộng, đốm trắng xếp hàng, đuôi dựng đứng. Nằm trọn trong khung, chừa trống phía dưới để đặt xe buýt so chiều dài.",
 [("whole animal inside the frame, ","whole animal inside the upper two thirds of the frame, empty plain blue water in the lower third, ")]),
cu("H04","H08","Nó há miệng kìa!"),
("H05","Trên lưng nó có bao nhiêu là chấm trắng","Chỉ thấy tấm lưng, đốm trắng tròn xếp hàng xen các vạch nhạt. Không có mắt, không có miệng.",M+"nham-voi.jpg",
 RF+"close-up of only the broad back of one whale shark filling the whole frame, dark blue-grey skin with many round white spots of slightly different sizes arranged in rows between thin pale lines, looking like a starry night sky, soft rippling light, ",0),
cu("H06","H09","nằm gọn trên bàn tay luôn"),
cu("H07","H10","có cái bụng biết phát sáng"),
cu("H08","H11","tên là cá mập cắt bánh"),
("H09","để lại mấy vết tròn ở phía mũi tàu","Chỉ thấy phần mũi tàu trơn, 3–4 vết tròn nhỏ, nông. Không cờ, không số, không có con cá.","",
 DK+"close-up of the smooth rounded dark grey nose of a submarine seen from the side, facing left, three or four small shallow perfectly round bite marks on its rubber-like surface, each about the size of a cookie, slightly funny, no holes going through, no flags, no numbers, no weapons, no animals, ",0),
cu("H10","H04","Nguyên bộ khung của cá mập không có một cái xương nào hết"),
("H11","Em thử bóp nhẹ cái vành tai của mình đi","Chỉ thấy cái tai và hai ngón tay. KHÔNG thấy rõ mặt.","",
 "extreme close-up of one child's ear seen from the side, two small fingers gently bending the top of the ear, a little black hair around it, face not visible, gentle and playful, no pain, plain pale cream background, ",1),
cu("H12","H05","hàng phía trước đang dùng, mấy hàng phía sau nằm chờ sẵn"),
cu("H13","H06","hàng triệu cái vảy bé tí"),
cu("H14","H12","Hai con mắt nằm ở hai đầu cái búa"),
cu("H15","H13","có hai con mắt ló lên khỏi lớp cát kìa"),
("H16","mùi loãng cỡ một giọt trong cái hồ bơi nhỏ","Hồ bơi nhỏ, nước trong. Chỉ một giọt đỏ đang rơi, nước KHÔNG bị nhuộm đỏ. Không có người.","",
 "a small clean rectangular backyard swimming pool with clear turquoise water seen from a high three-quarter angle, one single tiny round red drop falling just above the center of the water, the water completely clear and not red, small ripple rings, simple educational scene, no animals, ",0),
cu("H17","H14","Em nhìn xem nó đang ngậm cái gì trong miệng kìa?"),
cu("H18","H15","bên trong có em bé đang quẫy cái đuôi"),
("H19","Em bé nằm im re luôn rồi",OLD["H16"][3],"H18.png (bản đã chọn)",OLD["H16"][5],0),
cu("H20","H17","Cá mập mà biết đi bộ trên đá luôn!"),
cu("H21","H18","Bạn kia sao bơi chậm rì vậy"),
cu("H22","H19","trên mặt biển chỉ có mấy chiếc tàu gỗ chạy bằng buồm thôi"),
cu("H23","H02","từ hồi trên bờ còn chưa có một cái cây nào"),
cu("H24","H03","Mấy con khủng long này cũng ra đời sau cá mập"),
cu("H25","H20","nó to hơn cả bàn tay em nữa nè!"),
cu("H26","H21","nó có thể dài tới hai mươi bốn mét","Thân THON DÀI, không mập ú như cá mập trắng. Miệng khép. Chừa trống phía dưới để đặt hai xe buýt so chiều dài.",
 [("whole animal inside the frame, no attack","whole animal inside the upper two thirds of the frame, empty plain blue water in the lower third, no attack")]),
cu("H27","H22","Cá mập trắng! Nhìn vừa to vừa khỏe luôn"),
cu("H28","H23","Hai cái bóng đen này, cái nào là hải cẩu","Nhìn từ dưới lên. Hai bóng đen cạnh nhau, giống nhau tới mức khó phân biệt: người nằm trên ván và hải cẩu. Không thấy cá mập."),
("H29","cả thế giới hơn tám tỉ người","Trái đất tròn, nhiều biển xanh. Không chữ, không đường biên giới. Chừa trống bên phải để hiện con số.","",
 "one round planet Earth with large blue oceans and simple green and sand-colored continents, placed in the left half of the frame, soft white clouds, on a plain deep navy background with a few small stars, no country borders, wide empty space on the right half, ",0),
cu("H30","H24","ở trên bờ xây lâu đài cát","Có chòi cứu hộ, chú cứu hộ, một lâu đài cát ở phía trước. Cờ trơn một màu. Người ở xa, nhỏ.",
 [("two plain single-color flags","two plain single-color flags, one big sandcastle with a small bucket in the foreground on dry sand")]),
cu("H31","H25","Cái gì giăng dài như tấm rèm kia vậy"),
cu("H32","H26","nhờ có cá mập hổ đi tuần"),
("H33","Có nơi đã cấm bắt cá mập rồi","Rạn san hô khỏe, nhiều cá nhỏ, hai ba con cá mập rạn bơi thong thả. Không lưới, không tàu.","",
 "a bright healthy protected coral reef full of small colorful fish, two or three slender grey reef sharks with closed mouths swimming calmly above the corals, warm sunbeams, hopeful peaceful mood, no nets, no boats, ",0),
cu("H34","H27","Còn chỗ trống ở giữa, em dán hình Cá Mập sắt vào nha"),
cu("H35","H28","Tại bạn cá ngựa là một trong những con cá bơi chậm nhất thế giới"),
]
K3=next(a for a in g['A'] if a[0]=="K03")
V=("V01","Xe buýt để so chiều dài","","Nhìn ngang hoàn toàn, trọn chiếc xe. Không chữ, không số, không người.",
 "One simple full-size teal and cream city bus in exact flat side view facing left, whole bus inside the frame, windows empty, no people, no text, no numbers, no logos, isolated on a plain pure white background, no shadow, soft hand-painted children's book illustration, clean thin brown outlines, gentle watercolor shading")
# --- đối chiếu với kịch bản
khoi=[];sec=None;ten={}
for l in KB.splitlines():
    m=re.match(r'^## (\w+) \| (.+)$',l)
    if m: sec=m[1];ten[sec]=m[2];continue
    if l.startswith('## '): sec=None
    if sec and l.startswith('🎥'): khoi.append([sec,l,[]])
    elif sec and re.match(r'^[AB][!~?#>]?:',l): khoi[-1][2].append(l)
loi=0;cho={}
for c,q,*_ in H:
    b=[k for k in khoi if any(q in t for t in k[2])]
    if len(b)!=1 or not re.search(c+r'(?:_[a-z]+)?\b',b[0][1]): print("LECH",c,q,[x[1][:50] for x in b]);loi+=1
    else: cho[c]=b[0][0]
ma=set(re.findall(r'\b([HKVRN]\d\d)(?:_[a-z]+)?\b'," ".join(k[1] for k in khoi)));co={h[0] for h in H}|{"K01","K02","K03","V01","R01","R04","H36","N02"}
print("ma la:",ma-co,"| khong dung:",co-ma,"| khoi khong loi:",[k[1][:40] for k in khoi if not k[2]],"| loi",loi,"| so khoi",len(khoi))
for x in [K3[2]]+[f for h in H for f in h[3].split(" và ") if f and "bản đã chọn" not in f]: assert os.path.exists(x) or os.path.exists("../"+x),x
def dk(k):
    if not k: return "Không đính kèm hình nào"
    return "Đính kèm: "+("`H18.png` (bản đã chọn)" if "bản đã chọn" in k else " và ".join(f"`{x}`" for x in k.split(" và ")))
o=[f"""# Tập 05 Cá mập: prompt vẽ hình bằng Flow (bản đối thoại)

Khớp với kịch bản `tap05-ca-map.md`. **Bản này thay hoàn toàn bộ prompt cũ, mã hình đã đổi.** Flow chỉ vẽ ảnh tĩnh; chuyển động, chữ, con số do Claude thêm lúc dựng.

**Tổng cộng {len(H)+2} hình:** {len(H)} hình nội dung (H01–H{len(H)}), 1 hình hai anh em (K03), 1 đồ vật (V01).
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
|---|---|"""]
for s,t in ten.items():
    if any(k[0]==s for k in khoi):
        r=[]
        for k in khoi:
            if k[0]==s:
                for c in re.findall(r'\b[HKVRN]\d\d(?:_[a-z]+)?\b',k[1]): 
                    if c not in r: r.append(c)
        o.append(f"| {s} · {t} | {', '.join(r)} |")
o.append("\n---\n\n## A. Hai anh em và đồ vật (2 hình)\n")
for c,t,k,ck,p in (K3,V): o.append(f'**{c}. {t}**\n✅ Kiểm tra: {ck}\n📎 {dk(k)}\n```\n(create file name: "{c}") {p}\n```\n')
o.append(f"---\n\n## B. Hình nội dung ({len(H)} hình)\n")
for c,q,ck,k,p,ng in H: o.append(f'**{c}** · {cho.get(c)} · *“{q}”*\n✅ Kiểm tra: {ck}\n📎 {dk(k)}\n```\n(create file name: "{c}") Wide 16:9 illustration, {p}{ST}{"" if ng else NP}\n```\n')
o.append("""---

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
""")
open('kich-ban/sinh-vat/tap05-flow-prompts.md','w',encoding='utf8').write("\n".join(o))
