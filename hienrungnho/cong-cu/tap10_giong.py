"""Tập 10: đọc lời kể bằng giọng nam có sẵn của VieNeu (offline, không nhái giọng ai).
  ../.venv-vieneu/Scripts/python.exe cong-cu/tap10_giong.py thu "Thái Sơn"            -> đọc thử 2 câu
  ../.venv-vieneu/Scripts/python.exe cong-cu/tap10_giong.py doc "Thái Sơn" 0 3        -> đọc 4 lần mỗi câu, phần 0 trong 3 phần chạy cùng lúc
Câu đọc nằm ở D:/tmp/t10/g; cong-cu/tap10_dong.py chọn lần đọc tốt rồi ghép."""
import sys
from pathlib import Path
RA = Path("D:/tmp/t10/g")
LOI = ["Mẹ ơi, đáng lẽ con không nên được sinh ra trên đời này.",
 "Nói ra câu ấy, là một cậu bé mới năm, sáu tuổi, trong cuốn sách Cây cam ngọt của tôi.",
 "Nhà nghèo, cậu lại nghịch ngợm, nên hay bị đòn.",
 "Người lớn gọi cậu là con quỷ nhỏ. Nghe mãi, cậu cũng tin là thật.",
 "Cậu chẳng biết tâm sự cùng ai, ngoài một cây cam bé xíu ở sân sau.",
 "Rồi một ngày, cậu gặp ông Bồ.",
 "Ông không thấy con quỷ nào cả. Ông chỉ thấy một đứa trẻ giàu tình cảm, và thương cậu như con.",
 "Nhờ ông, cậu mới hiểu, thế nào là được yêu thương.",
 "Nhưng rồi, một tai nạn mang ông đi mãi. Cây cam nhỏ, cũng không còn.",
 "Cậu bé đau lòng, đến ngã bệnh.",
 "Vậy mà sự dịu dàng ông để lại, vẫn theo cậu suốt cả cuộc đời.",
 "Còn bạn, nếu có lúc nào bạn cũng nghĩ như cậu bé ấy, thì trong sách, có một câu trả lời dành cho bạn.",
 "Ai đã ở trên đời, tức là người đó xứng đáng được sinh ra, con ạ.",
 "Con cũng thế."]
if __name__ == "__main__":
    import numpy as np, soundfile as sf
    from vieneu import Vieneu
    v = Vieneu(); g = sys.argv[2]; RA.mkdir(parents=True, exist_ok=True)
    MOI = "Chuyện kể rằng. "      # câu mồi: máy hay nuốt âm đầu, nên đọc thêm câu này rồi cắt bỏ
    def doc(l, f):
        if f.exists(): return
        sr = v.sample_rate; a = np.asarray(v.infer(MOI + l, voice=g, temperature=.6, silence_p=.35), dtype=np.float32).ravel(); n = sr // 100
        e = np.sqrt(np.convolve(a ** 2, np.ones(n) / n, "same")[::n]); im = e < e.max() * .035; best = (0, 0, 0); i = 45
        while i < min(170, len(im)):               # khoảng lặng dài nhất trong 0,45-1,7 giây đầu
            j = i
            while j < len(im) and im[j]: j += 1
            if j - i > best[0]: best = (j - i, i, j)
            i = max(j, i + 1)
        if best[0] < 8: print("không thấy chỗ cắt", f.name, flush=True); return
        sf.write(f, a[max(best[1] + 2, best[2] - 9) * n:], sr)
    if sys.argv[1] == "thu": [doc(LOI[i], RA / f"thu_{g}_{i}.wav") for i in (0, 6)]
    else:
        a, n = int(sys.argv[3]), int(sys.argv[4]); [doc(l, RA / f"moi-{g}_{i:02d}_{k}.wav") for i, l in enumerate(LOI) if i % n == a for k in range(int(sys.argv[5]) if len(sys.argv) > 5 else 4)]
