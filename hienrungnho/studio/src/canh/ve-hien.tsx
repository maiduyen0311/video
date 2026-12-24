// Tập 1 · Về ngồi trước hiên (Mùa 1 "Cánh cửa Hiên").
import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import {W, H, FONT, ip, EO, EIO, rnd, Svg, Sky, Stars, Moon, Sun, Cloud, Fireflies, Glow, Hills, Grass, Palm, Char, Pop} from '../kit';
import {SceneProps} from '../types';
import {wf, Sfx, TitleCard, Tint, KetChung} from './chung';
import {May, Lop, Buoc, Song, DiToi, TiaNang, Bui, PhimXua, HienTai, NenXua, Buoi, KN} from './khong-gian';

// ================= Đồ dùng chung cho Mùa 1 =================
// Máy quay 2.5D, nhân vật bước đi, màu phim xưa: xem ./khong-gian.tsx
export {May} from './khong-gian';
/** Người đang đi (giữ tên cũ cho các cảnh đã viết). */
export const Di: React.FC<{src: string; x: number; y: number; h: number; flip?: boolean; op?: number; tint?: number; kieu?: 'tach' | 'lac'}> = (p) => <Buoc {...p} />;

/** Thành phố đêm nhìn từ tầng cao. */
const PhoDem: React.FC<{y: number; seed?: string}> = ({y, seed = 'pd'}) => {
  const f = useCurrentFrame();
  return <Svg>{[0, 1].map(l => Array.from({length: 11}).map((_, i) => {
    const w = 90 + rnd(seed + l + 'w' + i) * 60, h = 190 + rnd(seed + l + 'h' + i) * 380 - l * 90, x = i * 108 - 40 + l * 40;
    return <g key={l + '-' + i}><rect x={x} y={y - h} width={w} height={h + 500} fill={l ? '#1B2247' : '#262E5C'} />
      {Array.from({length: Math.floor(h / 34)}).map((_, r) => [0, 1, 2].map(c => { const v = rnd(seed + l + i + r + c); const nhay = v > .93 ? .5 + .5 * Math.sin(f / 13 + v * 90) : 1;
        return v > .52 ? <rect key={r + '-' + c} x={x + 12 + c * (w - 24) / 3} y={y - h + 14 + r * 34} width={(w - 24) / 3 - 8} height={16} fill={v > .8 ? '#FFD98A' : '#9DB4E8'} opacity={(l ? .75 : .45) * nhay} /> : null; }))}</g>;
  }))}</Svg>;
};

/** Mưa ngoài cửa kính: vệt mưa xa, giọt đọng và giọt trượt trên kính. Toạ độ theo khung cửa sổ. */
const MuaKinh: React.FC = () => {
  const f = useCurrentFrame();
  return <Svg>
    {Array.from({length: 90}).map((_, i) => { const v = 26 + rnd('mv' + i) * 22, y = (rnd('my' + i) * 900 + f * v) % 900 + 400, x = 60 + rnd('mx' + i) * 1000 - (y - 400) * .1, l = 40 + rnd('ml' + i) * 60;
      return <line key={i} x1={x} y1={y} x2={x - l * .1} y2={y + l} stroke="#C9D8FF" strokeWidth={1.5 + rnd('mw' + i) * 2} opacity={.18 + rnd('mo' + i) * .3} />; })}
    {Array.from({length: 60}).map((_, i) => <circle key={i} cx={100 + rnd('gx' + i) * 880} cy={480 + rnd('gy' + i) * 680} r={2.5 + rnd('gr' + i) * 5} fill="#DCE7FF" opacity={.25 + rnd('go' + i) * .3} />)}
    {Array.from({length: 13}).map((_, i) => { const t = (f * (1.6 + rnd('tv' + i) * 2.6) + rnd('tt' + i) * 900) % 900, x = 120 + rnd('tx' + i) * 840 + Math.sin(t / 50 + i) * 7, y = 440 + t;
      return <g key={i}><line x1={x} y1={y - 90} x2={x} y2={y} stroke="#DCE7FF" strokeWidth={4} opacity={.22} strokeLinecap="round" /><ellipse cx={x} cy={y} rx={6} ry={9} fill="#EAF1FF" opacity={.7} /></g>; })}
  </Svg>;
};

/** Phòng khách chung cư ban đêm. */
const PhongKhach: React.FC<{sang?: number; mua?: boolean}> = ({sang = 0, mua}) => <>
  <div style={{position: 'absolute', left: -300, top: -300, width: 1680, height: 2520, background: 'linear-gradient(180deg,#4A5288,#5A5F96)'}} />
  <div style={{position: 'absolute', left: 90, top: 470, width: 900, height: 700, overflow: 'hidden', borderRadius: 8}}>
    <div style={{position: 'absolute', left: -90, top: -470, width: W, height: H}}>
      <Lop p={.3} mo={1.5}><div style={{position: 'absolute', inset: -500}}><Sky c={['#0F1536', '#2A2F68', '#5A4A86']} stops={[30, 50, 63]} /></div>{!mua && <Stars n={26} seed="pk" yMax={800} />}</Lop>
      <Lop p={.5} mo={mua ? 2.5 : 1}><PhoDem y={1130} /></Lop>{mua && <><Tint color="#4A5A8A" op={.28} /><MuaKinh /></>}</div></div>
  <Svg><rect x={90} y={470} width={900} height={700} fill="none" stroke="#3C426E" strokeWidth={22} rx={8} /><line x1={540} y1={470} x2={540} y2={1170} stroke="#3C426E" strokeWidth={14} />
    <path d="M40,440 H1040" stroke="#565C8C" strokeWidth={12} /><path d="M50,446 C90,700 40,960 74,1210 L150,1210 C120,960 170,700 150,446Z" fill="#3A3F6B" /><path d="M1030,446 C990,700 1040,960 1006,1210 L930,1210 C960,960 910,700 930,446Z" fill="#3A3F6B" />
    <rect x={-300} y={1290} width={1680} height={930} fill="#8A6A55" /><rect x={-300} y={1290} width={1680} height={10} fill="#A88468" /></Svg>
  <Tint color="#FFC46B" op={.12 + sang * .2} blend="screen" />
</>;

// ---------- Sân nhà ngày xưa (rộng hơn khung hình: x từ -700 tới 1800) ----------
const Ga: React.FC<{x: number; y: number; s?: number; me?: boolean; i?: number}> = ({x, y, s = 1, me, i = 0}) => {
  const f = useCurrentFrame(); const t = f / 4 + i * 1.7, nh = Math.abs(Math.sin(t)) * 5, mo = me ? Math.max(0, Math.sin(f / 23)) * 14 : Math.max(0, Math.sin(f / 17 + i * 2)) * 18;
  return <g transform={`translate(${x},${y - nh}) scale(${s})`}>
    <path d={`M-8,0 L${-8 + Math.sin(t) * 9},24 M8,0 L${8 - Math.sin(t) * 9},24`} stroke="#D9902F" strokeWidth={6} strokeLinecap="round" />
    {me ? <><path d="M-60,-30 C-90,-80 -70,-96 -52,-88 C-40,-60 0,-66 26,-60 C56,-52 46,6 0,8 C-36,8 -54,-6 -60,-30Z" fill="#B4643A" /><path d="M-30,-40 Q0,-56 20,-30 Q0,-8 -30,-40Z" fill="#8F4A28" /></>
      : <ellipse cx={0} cy={-18} rx={27} ry={23} fill="#FFD65C" />}
    <g transform={me ? `translate(44,-74) rotate(${mo})` : `translate(20,-40) rotate(${mo})`}>
      <circle r={me ? 22 : 17} fill={me ? '#B4643A' : '#FFDF74'} /><path d={me ? 'M18,-4 L36,3 L18,9Z' : 'M14,-3 L26,2 L14,7Z'} fill="#E98A2B" /><circle cx={6} cy={-5} r={3.5} fill="#2B211C" />
      {me && <path d="M-10,-20 q4,-14 10,-2 q5,-12 10,2Z" fill="#D8403A" />}</g>
  </g>;
};

const MuoiGio: React.FC<{x: number; y: number; s?: number; n?: number; chau?: boolean}> = ({x, y, s = 1, n = 9, chau = true}) => {
  const f = useCurrentFrame();
  return <g transform={`translate(${x},${y}) scale(${s})`}>
    {Array.from({length: n * 2}).map((_, i) => <path key={i} d={`M${-50 + i * 100 / (n * 2)},-60 q${-10 + rnd('mg' + i) * 20},-26 ${-14 + rnd('mh' + i) * 28},${-34 - rnd('mk' + i) * 26}`} stroke="#5FA457" strokeWidth={8} strokeLinecap="round" fill="none" />)}
    {Array.from({length: n}).map((_, i) => <g key={i} transform={`translate(${-54 + i * 108 / Math.max(1, n - 1)},${-92 - rnd('mb' + i) * 34 + Math.sin(f / 15 + i) * 2})`}>
      {[0, 72, 144, 216, 288].map(a => <circle key={a} cx={Math.cos(a / 57.3) * 10} cy={Math.sin(a / 57.3) * 10} r={9} fill={i % 3 === 1 ? '#FF8FB8' : '#EE4F8D'} />)}<circle r={6} fill="#FFE27A" /></g>)}
    {chau && <><path d="M-66,-66 H66 L50,0 H-50Z" fill="#B9603C" /><rect x={-74} y={-76} width={148} height={20} rx={6} fill="#CC7248" /></>}
  </g>;
};

/** Sân nhà xưa trên tranh: nền xa + nhà sân, rồi tới người (children), rồi rào vườn và cây sát máy.
 *  den: tranh thứ hai hiện dần lên trên (vd. chiều sang tối), mức den_op. */
const SanXua: React.FC<{buoi?: Buoi; den?: Buoi; den_op?: number; ga?: boolean; nang?: boolean; children?: React.ReactNode}> = ({buoi = 'chieu', den, den_op = 0, ga = true, nang = true, children}) => {
  const f = useCurrentFrame();
  return <>
    <NenXua buoi={buoi} phan="sau" />{den && <NenXua buoi={den} phan="sau" op={den_op} />}
    {ga && <Svg>{[0, 1, 2, 3, 4].map(i => <Ga key={i} x={520 + f * 1.1 - i * 46 - (i % 2) * 10} y={1262 + (i % 3) * 14} s={.55} i={i} />)}<Ga x={610 + f * 1.1} y={1262} s={.85} me /></Svg>}
    {children}
    <NenXua buoi={buoi} phan="truoc" />{den && <NenXua buoi={den} phan="truoc" op={den_op} />}
    {nang && buoi !== 'toi' && <TiaNang x={1500} y={300} goc={12} op={.3 * (1 - den_op)} />}
    <Lop p={1.3} mo={1}><Bui n={40} seed={'s' + buoi} vung={[0, 500, 2560, 1800]} mau={buoi === 'toi' ? '#CFE3FF' : '#FFE3A8'} /></Lop>
  </>;
};

/** Chỗ ngồi quen của cả nhà (toạ độ cảnh = toạ độ tranh x KN). Ba và hai anh em ngồi trên giường tre của tranh,
 *  mẹ nhặt rau trước đống rơm. GOC: điểm các lớp tranh luôn khớp nhau (giữa giường tre). */
const GOC: [number, number] = [1130, 1040];
const T = (x: number, y: number): [number, number] => [x * KN, y * KN];
const CHO = {me: T(360, 560), ba: T(572, 467), do: T(463, 470), xu: T(503, 469),
  doDung: T(452, 506), xuDung: T(515, 509), vao: T(250, 552)};
const BaMe: React.FC = () => <>
  <Song src="me_nhatrau" x={CHO.me[0]} y={CHO.me[1]} h={240} seed={1} />
  <Song src="ba_tra_ngoi" x={CHO.ba[0]} y={CHO.ba[1]} h={200} seed={2} shadow={false} />
</>;
const HaiDuaNgoi: React.FC<{xu?: string}> = ({xu = 'xu_ngoihoa'}) => <>
  <Song src="do_ngoi2" x={CHO.do[0]} y={CHO.do[1]} h={150} seed={7} shadow={false} /><Song src={xu} x={CHO.xu[0]} y={CHO.xu[1]} h={146} seed={8} shadow={false} />
</>;
/** Hai anh em từ ngoài ngõ (bên đống rơm) đi vào, đứng lại trước giường tre. */
const HaiDuaVao: React.FC<{a: number}> = ({a}) => <>
  <DiToi src="do_chao" a={a} b={a + 78} x0={CHO.vao[0]} y0={CHO.vao[1]} x1={CHO.doDung[0]} y1={CHO.doDung[1]} h0={235} h={215} seed={3} />
  <DiToi src="xu_vui" a={a + 10} b={a + 92} x0={CHO.vao[0] - 90} y0={CHO.vao[1] + 20} x1={CHO.xuDung[0]} y1={CHO.xuDung[1]} h0={215} h={195} seed={4} />
</>;

const LaRoi: React.FC<{n?: number; w?: number; x0?: number}> = ({n = 7, w = 1400, x0 = -100}) => {
  const f = useCurrentFrame();
  return <Svg>{Array.from({length: n}).map((_, i) => { const t = (f * (1.3 + rnd('l' + i)) + rnd('lt' + i) * 1500) % 1500;
    return <path key={i} transform={`translate(${x0 + rnd('lx' + i) * w + Math.sin(t / 60 + i) * 70},${300 + t}) rotate(${Math.sin(t / 34 + i) * 70}) scale(1.1)`} d="M0,0 C10,-18 34,-20 44,0 C34,16 10,16 0,0Z" fill={['#D9A441', '#C77B35', '#9DB04E'][i % 3]} />; })}</Svg>;
};

// ================= 13 cảnh =================
const canChu = (words: string[]) => words.reduce<number[]>((a, w) => [...a, a[a.length - 1] + w.length + 2 + (/[,.]$/.test(w) ? 6 : 0)], [0]);

/** 1. Đêm mưa, Xu đọc sách; câu văn chạm lòng; lặng đi, cầm tấm hình cũ, ký ức ùa về. Đoạn lặng không có lời. */
const DocSach: React.FC<SceneProps> = ({dur, lines, sc}) => {
  const f = useCurrentFrame(); const q = lines[0]; const words = (sc.trich as string).split(' '), cw = canChu(words), tong = cw[cw.length - 1];
  const luc = (i: number) => q.s + (q.e - q.s) * cw[i] / tong;
  const nua = words.findIndex(w => /,$/.test(w)) + 1, trang = Math.round(luc(nua)) - 2, lang = q.e + 26;
  return <AbsoluteFill><HienTai>
    {f < trang ? <><May moc={[[0, 520, 1010, 1.12], [trang, 500, 1130, 1.4]]}>
      <PhongKhach mua /><Glow x={860} y={1130} r={520} color="#FFC46B" op={.6} id="den" />
      <Svg><rect x={853} y={1120} width={14} height={520} fill="#6B5A48" /><ellipse cx={860} cy={1645} rx={80} ry={16} fill="#51443A" /><path d="M790,1130 L820,990 H900 L930,1130Z" fill="#FFDf9A" /></Svg>
      <Char src="xl_sach" x={470} y={1660} h={690} anim="bob" from="none" shadow={false} />
    </May>
      <AbsoluteFill style={{background: 'linear-gradient(180deg,rgba(15,18,45,.72) 8%,rgba(15,18,45,.5) 34%,rgba(15,18,45,0) 48%)'}} />
      <div style={{position: 'absolute', left: 90, top: 270, width: 900, textAlign: 'center', fontFamily: FONT.trich, fontSize: 96, lineHeight: 1.35, color: '#FFF3D6', textShadow: '0 4px 18px rgba(0,0,0,.6)'}}>
        {words.slice(0, nua).map((w, i) => <span key={i} style={{display: 'inline-block', marginRight: 22, opacity: ip(f, [luc(i) - 5, luc(i) + 4], [.38, 1])}}>{w}</span>)}</div></>
    : f < lang ? <AbsoluteFill style={{background: '#2A2A48'}}><May moc={[[trang, 540, 960, 1.0], [lang, 540, 940, 1.1]]}>
        <Glow x={760} y={700} r={900} color="#FFC46B" op={.55} id="trg" />
        <div style={{position: 'absolute', left: 60, top: 390, width: 960, height: 1230, background: 'linear-gradient(90deg,#D9C29A 0%,#F7E9CB 9%,#FBF1DA 60%,#F1E0BC 100%)', borderRadius: '6px 26px 26px 6px', boxShadow: '-14px 10px 0 #C9AF84, 0 40px 80px rgba(0,0,0,.5)', transform: 'rotate(-1.5deg)'}}>
          {[90, 140, 190, 1000, 1050, 1100].map((y, i) => <div key={y} style={{position: 'absolute', left: 110, top: y, width: [740, 700, 420, 740, 690, 500][i], height: 12, borderRadius: 6, background: '#B9A27C', opacity: .45}} />)}
          <div style={{position: 'absolute', left: 110, top: 285, width: 760, fontFamily: FONT.trich, fontSize: 80, lineHeight: 1.42, color: '#4A2E1C'}}>
            {words.map((w, i) => { const o = ip(f, [luc(i) - 3, luc(i) + 8], [0, 1]);
              return <span key={i} style={{display: 'inline-block', marginRight: 18, opacity: .28 + .72 * o, backgroundImage: 'linear-gradient(transparent 58%, rgba(255,205,90,.75) 58%)', backgroundSize: `${o * 100}% 100%`, backgroundRepeat: 'no-repeat'}}>{w}</span>; })}
            <div style={{marginTop: 26, fontFamily: FONT.tieuDe, fontWeight: 700, fontSize: 40, color: '#A5533C'}}>{sc.sach}</div>
          </div>
        </div></May></AbsoluteFill>
    : <May moc={[[lang, 540, 1060, 1.15], [dur - 44, 575, 1010, 1.6], [dur - 8, 636, 1026, 4.2]]}>
      <PhongKhach mua /><Glow x={620} y={1150} r={420} color="#FFD79A" op={.45} id="p1" />
      <Char src="xl_anh" x={540} y={1640} h={860} anim="still" from="none" />
    </May>}
    </HienTai><Tint color="#FFF0CF" op={ip(f, [dur - 30, dur - 13], [0, 1])} />
  </AbsoluteFill>;
};

/** Màn sáng ấm tan ra: ký ức hiện lên, không lộ bóng hai cảnh chồng nhau. */
const TanSang: React.FC = () => { const f = useCurrentFrame(); return <Tint color="#FFF0CF" op={ip(f, [12, 36], [1, 0])} />; };

/** 5. Toàn cảnh sân nhà + tên tập. Hai anh em từ ngoài ngõ đi vào sân. */
const HienNha: React.FC<SceneProps> = ({dur}) => <AbsoluteFill>
  <PhimXua><May goc={GOC} moc={[[0, 1280, 960, 1.08], [dur, 1200, 1000, 1.18]]}>
    <SanXua><BaMe /><HaiDuaVao a={6} /></SanXua><LaRoi n={10} w={2600} x0={0} /></May></PhimXua>
  <TanSang />
  <TitleCard so={1} ten="Về ngồi trước hiên" delay={24} out={dur - 20} />
</AbsoluteFill>;

/** 6. Nhìn quanh: lia chậm mẹ → ba uống trà trên chõng → bầy gà → cả sân. */
const NhinQuanh: React.FC<SceneProps> = ({dur, lines}) => {
  const [a, b, c] = lines;
  return <AbsoluteFill><PhimXua><May goc={GOC} moc={[[0, 800, 1120, 1.5], [a.e, 820, 1110, 1.55], [b.s + 14, 1250, 960, 1.65], [b.e + 4, 1265, 955, 1.7], [c.s + 16, 1000, 1150, 1.45], [c.e, 1150, 1140, 1.4], [dur, 1300, 1000, 1.14]]}>
    <SanXua><BaMe /></SanXua><LaRoi n={10} w={2600} x0={0} /></May></PhimXua></AbsoluteFill>;
};

/** 7. Ba gọi: hai anh em từ ngoài ngõ đi vào, đứng trước giường tre. */
const BaGoi: React.FC<SceneProps> = ({dur}) => <AbsoluteFill><PhimXua>
  <May goc={GOC} moc={[[0, 1265, 960, 1.7], [22, 1240, 975, 1.6], [58, 1050, 1060, 1.3], [dur, 1060, 1060, 1.34]]}>
    <SanXua ga={false}><BaMe /><HaiDuaVao a={22} /></SanXua></May>
</PhimXua></AbsoluteFill>;

/** 8. Ngồi thôi: hai anh em ngồi trên giường tre cạnh ba, không có gì xảy ra. */
const NgoiThoi: React.FC<SceneProps> = ({dur, lines}) => {
  const f = useCurrentFrame(); const xong = lines[1].e;
  return <AbsoluteFill><PhimXua><May goc={GOC} moc={[[0, 1110, 980, 1.75], [xong, 1110, 975, 1.85], [dur, 1250, 990, 1.12]]}>
    <SanXua ga={false}><BaMe /><HaiDuaNgoi xu={f < xong + 10 ? 'xu_ngoihoa2' : 'xu_ngoihoa'} />
      <Svg><Ga x={700 + f * .8} y={1290} s={.6} i={2} /></Svg></SanXua><LaRoi n={8} w={2600} x0={0} /></May></PhimXua></AbsoluteFill>;
};

/** Buổi chiều cuối: trời chuyển tối, người mờ dần, còn lại cái giường tre trống. */
const LanCuoi: React.FC<SceneProps> = ({dur, lines}) => {
  const f = useCurrentFrame(); const con = ip(f, [wf(lines, 0, 'hóa'), lines[0].e + 6], [1, 0], EIO);
  return <AbsoluteFill><PhimXua><May goc={GOC} moc={[[0, 1130, 990, 1.6], [dur, 1250, 990, 1.12]]}>
    <SanXua ga={false} den="toi" den_op={ip(f, [6, dur - 16], [0, 1], EIO)}>
      <div style={{position: 'absolute', inset: 0, opacity: con}}><BaMe /><HaiDuaNgoi /></div></SanXua>
    <LaRoi n={8} w={2600} x0={0} /></May></PhimXua></AbsoluteFill>;
};

/** 9. Câu văn của Thạch Lam trên nền chiều quê. */
const TrichThachLam: React.FC<SceneProps> = ({dur, lines, sc}) => {
  const f = useCurrentFrame(); const q = lines[sc.qline ?? 1]; const words = (sc.trich as string).split(' '), cw = canChu(words), tong = cw[cw.length - 1];
  const luc = (i: number) => q.s + (q.e - q.s) * cw[i] / tong;
  const moc = [0, ...(sc.cum as number[]), words.length];
  return <AbsoluteFill>
    <PhimXua><May goc={GOC} moc={[[0, 1330, 900, 1.12], [dur, 1260, 990, 1.2]]}>
      <SanXua ga={false}><BaMe /><HaiDuaNgoi /></SanXua>
      <Fireflies n={18} seed="tl" area={[300, 900, 2300, 1700]} size={.8} />
    </May></PhimXua>
    <div style={{position: 'absolute', left: 130, top: 420, width: 820, height: 380, borderRadius: 190, background: 'rgba(45,25,55,.5)', filter: 'blur(50px)', transform: 'scale(1.25)', opacity: ip(f, [6, 24], [0, 1])}} />
    {moc.slice(0, -1).map((a, k) => { const b = moc[k + 1], cuoi = k === moc.length - 2, het = cuoi ? 1e6 : luc(b);
      return f >= luc(a) - 2 && f < het ? <div key={k} style={{position: 'absolute', left: 90, top: 390, width: 900, height: 330, display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center', opacity: cuoi ? 1 : ip(f, [het - 9, het - 2], [1, 0]),
        fontFamily: FONT.trich, fontSize: 78, lineHeight: 1.4, color: '#FFF6E0', textShadow: '0 3px 14px rgba(50,20,40,.75)'}}><div>
        {words.slice(a, b).map((w, n) => <span key={n} style={{display: 'inline-block', marginRight: 19, opacity: ip(f, [luc(a + n) - 2, luc(a + n) + 7], [0, 1])}}>{w}</span>)}</div></div> : null; })}
    <div style={{position: 'absolute', left: 80, top: 760, width: 920, textAlign: 'center', fontFamily: FONT.tieuDe, fontWeight: 700, fontSize: 44, color: '#FFD98A', opacity: ip(f, [14, 32], [0, 1])}}>{sc.sach}</div>
  </AbsoluteFill>;
};

/** 10. Câu 1: hai anh em lớn lên, đi thật xa. Câu 2: chỗ muốn tới nhất vẫn là cái hiên. */
const HoaRa: React.FC<SceneProps> = ({dur, lines}) => {
  const f = useCurrentFrame(); const cat = lines[1].s - 6, ve = wf(lines, 1, 'nơi'), tinh = lines[1].e + 26;
  return <AbsoluteFill>
    {f < ve ? <HienTai><May moc={[[0, 540, 1010, 1.12], [ve, 540, 960, 1.0]]}>
      <Lop p={.08}><div style={{position: 'absolute', inset: -500}}><Sky c={['#6A68A8', '#EE9A7C', '#FFD08E', '#FFE8B8']} stops={[23, 44, 57, 63]} /></div><Sun x={760} y={1010} r={120} /></Lop>
      <Lop p={.25}><Cloud x={180} y={520} s={.9} speed={.2} color="#FBC4A8" op={.85} /><Cloud x={800} y={430} s={.75} speed={.16} color="#FBC4A8" op={.8} /></Lop>
      <Lop p={.45} mo={1}><div style={{position: 'absolute', inset: 0, transform: `translateX(${-f * .12}px)`}}><Hills y={1130} color="#B87A74" amp={46} seed={3} /></div></Lop>
      <Lop p={.75}><div style={{position: 'absolute', inset: 0, transform: `translateX(${-f * .5}px)`}}><Palm x={150} y={1260} s={.9} dark /><Palm x={1080} y={1250} s={.8} dark flip /><Palm x={1700} y={1255} s={.85} dark /></div></Lop>
      <Svg><rect x={-200} y={1220} width={1480} height={900} fill="#A9A05A" />{Array.from({length: 7}).map((_, i) => <path key={i} d={`M-200,${1236 + i * i * 7} H1280`} stroke="#D9C878" strokeWidth={4 + i * 2} opacity={.6} />)}
        <path d="M-200,1560 H1280 V1790 H-200Z" fill="#D9A873" /><path d="M-200,1560 H1280" stroke="#B98652" strokeWidth={8} />
        {Array.from({length: 26}).map((_, i) => <ellipse key={i} cx={((rnd('rd' + i) * 1700 - f * 2.4) % 1700 + 1700) % 1700 - 250} cy={1590 + rnd('re' + i) * 170} rx={14 + rnd('rf' + i) * 28} ry={5} fill="#C48F5B" />)}</Svg>
      <Di src="dl_balo" x={ip(f, [0, ve], [600, 760])} y={1700} h={720} /><Di src="xl_gio2" x={ip(f, [0, ve], [210, 330])} y={1725} h={680} />
      <Lop p={1.5}><div style={{position: 'absolute', inset: 0, transform: `translateX(${-(f * 2.4) % 60}px)`}}><Grass y={1930} color="#7C7A40" n={80} h={130} seed="hr" /></div></Lop>
    </May></HienTai> : f < tinh ? <PhimXua muc={.85}><May goc={GOC} moc={[[ve, 1260, 1000, 1.12], [tinh, 1120, 985, 1.75]]}>
      <SanXua buoi="toi" ga={false}><BaMe /><HaiDuaNgoi /></SanXua>
      <Fireflies n={22} seed="hr" area={[300, 1000, 2300, 1600]} size={.8} />
    </May></PhimXua> : <HienTai><May moc={[[tinh, 540, 1010, 1.5], [dur, 540, 990, 1.2]]}>
      <PhongKhach /><Svg><circle cx={760} cy={620} r={46} fill="#FFF3C4" /></Svg><Glow x={760} y={620} r={190} color="#FFF3C4" op={.5} id="trangT" /><Glow x={560} y={1150} r={420} color="#FFD79A" op={.45} id="ve" />
      <Char src="xl_dung" x={540} y={1640} h={860} anim="bob" from="none" />
    </May></HienTai>}
    <Tint color="#FFFBE8" op={f < ve ? ip(f, [Math.max(cat, ve - 12), ve], [0, .9]) : f < tinh ? Math.max(ip(f, [ve, ve + 14], [.9, 0]), ip(f, [tinh - 14, tinh], [0, 1])) : ip(f, [tinh, tinh + 22], [1, 0])} />
  </AbsoluteFill>;
};

/** Vài giọt còn sót nhỏ từ mép mái xuống sàn. */
const GiotTanh: React.FC = () => { const f = useCurrentFrame();
  return <>{[260, 470, 690, 905].map((x, i) => { const t = (f + i * 23) % 84, y = 300 + Math.min(1, (t / 26) ** 2) * 1530, v = t - 26;
    return t < 26 ? <ellipse key={i} cx={x} cy={y} rx={4} ry={11} fill="#DCE7FF" opacity={.85} /> : v < 26 ? <ellipse key={i} cx={x} cy={1836} rx={v * 3} ry={v * .6} fill="none" stroke="#DCE7FF" strokeWidth={3} opacity={.6 * (1 - v / 26)} /> : null; })}</>; };

const NenBanCong: React.FC = () => <>
  <Lop p={.06}><div style={{position: 'absolute', inset: -700}}><Sky c={['#0F1536', '#2A2F68', '#6A5490', '#C98A8E']} stops={[30, 48, 58, 66]} /></div>
    <Stars n={60} seed="bc" yMax={900} /><Moon x={850} y={770} r={62} /></Lop>
  <Lop p={.4} mo={1.2}><PhoDem y={1330} seed="bc" /></Lop>
  <Svg>
    <rect x={-200} y={1500} width={1480} height={620} fill="#4A4F74" /><rect x={-200} y={1500} width={1480} height={14} fill="#6A7098" />
    {Array.from({length: 13}).map((_, i) => <line key={i} x1={i * 100 - 60} y1={1500} x2={i * 170 - 480} y2={2100} stroke="#3C4166" strokeWidth={5} />)}
    <rect x={-200} y={1190} width={1480} height={24} rx={10} fill="#8B92BC" />{Array.from({length: 20}).map((_, i) => <rect key={i} x={-150 + i * 72} y={1210} width={9} height={292} fill="#7078A6" />)}
    <path d="M-220,300 H1300 V-214 H-220Z" fill="#2A2F55" />
    {/* cửa phòng khách mở, đèn vàng hắt ra; sàn còn ướt mưa */}
    <defs><linearGradient id="phong" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stopColor="#FFE3A6" /><stop offset="100%" stopColor="#F3B96A" /></linearGradient>
      <linearGradient id="hatSang" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stopColor="#FFCB78" stopOpacity={.75} /><stop offset="100%" stopColor="#FFCB78" stopOpacity={0} /></linearGradient></defs>
    <path d="M150,1540 L-200,1540 L-200,2120 L900,2120Z" fill="url(#hatSang)" />
    <rect x={-220} y={420} width={370} height={1120} fill="url(#phong)" /><path d="M-220,420 H60 C40,800 90,1200 40,1540 H-220Z" fill="#FFF3D6" opacity={.55} /><rect x={140} y={400} width={24} height={1145} fill="#6B5A6E" /><rect x={-220} y={400} width={384} height={24} fill="#6B5A6E" />
    {[[420, 1850, 190], [860, 1790, 150], [700, 1990, 230]].map(([x, y, r], i) => <g key={i}><ellipse cx={x} cy={y} rx={r} ry={r * .16} fill="#8C97CC" opacity={.32} /><ellipse cx={x - r * .2} cy={y - 3} rx={r * .5} ry={r * .06} fill="#FFE6B0" opacity={.35} /></g>)}
    <GiotTanh />
  </Svg>
</>;

/** Ghế gỗ dài và bộ ấm trà nhỏ, có tấm hình cũ dựng bên cạnh. */
const GheTra: React.FC<{tra?: boolean}> = ({tra}) => { const f = useCurrentFrame(); return <><Svg>
  <g transform="translate(560,1800)"><path d="M-130,0 L-140,110 M130,0 L140,110" stroke="#6E4A30" strokeWidth={22} strokeLinecap="round" /><rect x={-165} y={-22} width={330} height={34} rx={8} fill="#9A6A42" /><rect x={-165} y={-22} width={330} height={10} rx={5} fill="#B98357" />
    {tra && <><path d="M-62,-24 C-92,-50 -84,-92 -40,-92 C4,-92 12,-50 -18,-24Z" fill="#F4EBDD" /><path d="M8,-66 Q40,-78 46,-96" stroke="#F4EBDD" strokeWidth={11} fill="none" strokeLinecap="round" /><circle cx={-40} cy={-98} r={8} fill="#C98B5B" /><path d="M-58,-62 q18,14 36,0" stroke="#5B8FC7" strokeWidth={5} fill="none" />
      {[62, 112].map(x => <path key={x} d={`M${x - 19},-52 H${x + 19} L${x + 13},-23 H${x - 13}Z`} fill="#F4EBDD" />)}
      {[62, 112].map((x, i) => <path key={x} d={`M${x},-62 q${Math.sin(f / 12 + i) * 10},-18 0,-36 q${-Math.sin(f / 12 + i) * 10},-16 0,-30`} stroke="#fff" strokeWidth={5} fill="none" opacity={.35} strokeLinecap="round" />)}</>}
  </g></Svg>
  {tra && <div style={{position: 'absolute', left: 396, top: 1672, width: 92, height: 106, background: '#FFFDF6', transform: 'rotate(-6deg)', boxShadow: '0 4px 8px rgba(0,0,0,.35)'}}>
    <div style={{position: 'absolute', left: 7, top: 7, width: 78, height: 76, overflow: 'hidden', background: 'linear-gradient(#E9CFA0,#C99C68)', filter: 'sepia(.55)'}}>
      <Img src={staticFile('nv/do_ngoi2.png')} style={{position: 'absolute', height: 60, left: -2, bottom: 2}} /><Img src={staticFile('nv/xu_ngoihoa.png')} style={{position: 'absolute', height: 56, right: -2, bottom: 2}} /></div></div>}
  </>; };

/** 12. Mưa tạnh ở nhà mình: Xu ra ban công, gọi anh Hai qua, hai anh em đứng nói chuyện. */
const BanCong: React.FC<SceneProps> = ({dur, lines}) => {
  const f = useCurrentFrame(); const muoi = wf(lines, 1, 'mười'), goi = wf(lines, 0, 'gọi') - 6, noi = lines[1].s - 4, can = lines[2].s - 4, cuoi = lines[3].s - 4;
  const toi = ip(f, [goi, goi + 34], [0, 1], EO), am = ip(f, [cuoi, dur - 20], [0, 1]);
  return <AbsoluteFill><HienTai>
    {f >= can && f < cuoi ? <May moc={[[can, 500, 1700, 3.0], [cuoi, 452, 1712, 4.0]]}><NenBanCong /><Glow x={300} y={1650} r={620} color="#FFC978" op={.5} id="canTra" />
      <Char src="xl_dung" x={375} y={1735} h={790} anim="bob" from="none" /><Char src="dl_ke" x={750} y={1745} h={850} anim="bob" from="none" /><GheTra tra /></May>
    : <May moc={f < can ? [[0, 400, 1330, 1.45], [goi - 6, 420, 1310, 1.38], [goi + 24, 550, 1200, 1.1], [can, 550, 1210, 1.16]] : [[cuoi, 560, 1290, 1.3], [dur, 540, 1080, 1.02]]}>
      <NenBanCong />
      <Glow x={170} y={1500} r={760} color="#FFC978" op={.25 + .5 * am} id="amNha" />
      <Svg><MuoiGio x={985} y={1650} s={1.35} n={5} /></Svg>
      {f < goi ? <Char src="xl_sach" x={400} y={1715} h={600} anim="bob" from="none" shadow={false} />
        : <Char src="xl_dung" x={375} y={1735} h={790} anim="bob" from="none" />}
      {f >= goi && (f < noi ? <Di src="dl_chao" x={1250 - 500 * toi} y={1745} h={850} kieu="lac" /> : <Char src={f < cuoi ? 'dl_ke' : 'dl_dung'} x={750} y={1745} h={850} anim="bob" from="none" />)}
      {f >= goi && <GheTra tra />}
      {f >= cuoi && <Fireflies n={16} seed="bcf" area={[0, 1100, W, 1700]} size={.7} />}
    </May>}
    </HienTai><Tint color="#FFD9A0" op={.06 * am} blend="screen" />
    <Pop text="15 phút" x={540} y={560} delay={muoi} size={130} color="#FFE27A" dur={70} rot={-4} />
  </AbsoluteFill>;
};

export const CANH: Record<string, React.FC<SceneProps>> = {DocSach, HienNha, NhinQuanh, BaGoi, NgoiThoi, TrichThachLam, LanCuoi, HoaRa, BanCong, KetKenh: KetChung};
