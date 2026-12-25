"""Đọc lời bằng giọng có sẵn để làm nền cảm xúc: doc_nen.py "<Tên giọng>" <nhãn>"""
import sys, numpy as np, soundfile as sf
from pathlib import Path
from vieneu import Vieneu
THO = Path(__file__).resolve().parent.parent / "giong/thu/2-mien/_tho"
LOI = ["Hồi nhỏ, chiều nào hai anh em cũng ngồi ngoài hiên... đợi tiếng xe của ba.",
       "Có lần, mình thấy ba đứng ngoài ngõ, thật lâu. Ba lau mặt, phủi áo, rồi mới cười, bước vô nhà.",
       "Lớn lên, mình mới hiểu... Ba để cái mệt lại ngoài ngõ, chỉ đem nụ cười về cho tụi mình.",
       "Tối nay, gọi cho ba nha. Hỏi một câu thôi... ba ăn cơm chưa?"]
v = Vieneu()
for i, l in enumerate(LOI):
    for k in range(3):
        a = np.asarray(v.infer(l, voice=sys.argv[1], temperature=.8, silence_p=.35), dtype=np.float32).ravel()
        sf.write(THO / f"nen-{sys.argv[2]}_{i}_{k}.wav", a, v.sample_rate)
print("xong", sys.argv[1])
