import React from 'react';
import {AbsoluteFill, Html5Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig, spring} from 'remotion';
import {FONT, ip, outline, LaCay, MAU, EB} from '../kit';
import {Line} from '../types';

/** Khung (tính từ đầu cảnh) lúc bắt đầu chữ có chứa `sub` trong câu `li`; không thấy thì đầu câu. */
export const wf = (lines: Line[], li: number, sub?: string) => {
  const L = lines[Math.min(li, lines.length - 1)];
  if (!sub) return L.s;
  const w = L.words.find(w => w.w.toLowerCase().includes(sub.toLowerCase()));
  return w ? w.s : L.s;
};

export const Sfx: React.FC<{at: number; src: string; vol?: number}> = ({at, src, vol = 0.6}) =>
  <Sequence from={Math.max(0, Math.round(at))} durationInFrames={60} layout="none"><Html5Audio src={staticFile(src)} volume={vol} /></Sequence>;

/** Bảng tên tập ở cảnh mở đầu. */
export const TitleCard: React.FC<{so: number; ten: string; delay?: number; out?: number}> = ({so, ten, delay = 8, out = 9999}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const s = spring({frame: f - delay, fps, config: {damping: 10, stiffness: 120}});
  const o = ip(f, [out, out + 12], [1, 0]);
  return <div style={{position: 'absolute', left: 540, top: 640, whiteSpace: 'nowrap', transform: `translate(-50%,-50%) rotate(${-4 + Math.sin(f / 20) * 1.2}deg) scale(${s})`, opacity: o}}>
    <div style={{background: MAU.do, borderRadius: 28, padding: '22px 54px 26px', border: '6px dashed #FFE9C7', boxShadow: '0 14px 0 rgba(0,0,0,.25)', textAlign: 'center'}}>
      <div style={{fontFamily: FONT.tieuDe, fontWeight: 600, fontSize: 36, color: '#FFE9C7', display: 'flex', gap: 10, alignItems: 'center', justifyContent: 'center'}}>
        <LaCay size={34} color="#BFF0A8" />Chuyện ở Hiên Rừng Nhỏ · Tập {so}</div>
      <div style={{fontFamily: FONT.tieuDe, fontWeight: 800, fontSize: 92, color: '#fff', lineHeight: 1.05}}>{ten}</div>
    </div>
  </div>;
};

/** Huy hiệu năm (dấu mốc ký ức). */
export const YearBadge: React.FC<{text: string; x?: number; y?: number; delay?: number}> = ({text, x = 160, y = 470, delay = 10}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const s = spring({frame: f - delay, fps, config: {damping: 9, stiffness: 160}});
  return <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) rotate(${-10 + Math.sin(f / 15) * 3}deg) scale(${s})`,
    width: 190, height: 190, borderRadius: '50%', background: MAU.vang, border: '8px solid #fff', boxShadow: '0 10px 0 rgba(0,0,0,.2)',
    display: 'flex', alignItems: 'center', justifyContent: 'center', flexDirection: 'column', fontFamily: FONT.tieuDe, color: '#7A3B12'}}>
    <div style={{fontSize: 30, fontWeight: 600, marginBottom: -12}}>ký ức</div><div style={{fontSize: 56, fontWeight: 800}}>{text}</div>
  </div>;
};

/** Lớp phủ màu (tối dần / sáng dần). */
export const Tint: React.FC<{color: string; op: number; blend?: any}> = ({color, op, blend}) =>
  <AbsoluteFill style={{background: color, opacity: op, mixBlendMode: blend}} />;

export {FONT, outline, EB};

// ================= Mẫu dùng chung cho mọi tập =================
import {Img} from 'remotion';
import {Camera, Fireflies, Glow, DenDau, Sky, Stars, Cloud, Char} from '../kit';
import {SceneProps} from '../types';

/** Trích sách: chữ hiện dần theo giọng đọc. kieu 'vo' = trang vở kẻ dòng, 'sao' = bầu trời sao + hành tinh nhỏ. */
export const TrichVo: React.FC<SceneProps & {kieu?: 'vo' | 'sao'}> = ({dur, lines, sc, kieu = 'vo'}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const open = spring({frame: f - 4, fps, config: {damping: 14}});
  const q = lines[sc.qline ?? 1] ?? lines[lines.length - 1];
  const words = (sc.trich as string).split(' ');
  const per = (q.e - q.s) / words.length;
  const sao = kieu === 'sao';
  const textCol = sao ? '#FFF3D6' : '#2E4A7A';
  return <AbsoluteFill style={{background: sao ? 'linear-gradient(180deg,#0E1438,#2B2F6B 60%,#5B4B8A)' : 'radial-gradient(ellipse at 50% 45%, #FFF3DA 0%, #F1D3A4 60%, #C99A6B 100%)'}}>
    <Camera dur={dur} z={[1.0, 1.06]}>
      {sao ? <Stars n={110} seed="trs" yMax={1900} /> : <Fireflies n={24} seed="bui" area={[0, 200, 1080, 1800]} color="#FFFFFF" size={0.5} />}
      {!sao && <div style={{position: 'absolute', left: 90, top: 470, width: 900, height: 1020, transform: `rotate(${-2 + (1 - open) * 8}deg) scale(${0.7 + open * 0.3})`, opacity: open,
        background: 'repeating-linear-gradient(180deg, #FFFDF6 0, #FFFDF6 78px, #B9D3EA 78px, #B9D3EA 81px)', borderRadius: 14, boxShadow: '0 18px 30px rgba(90,50,20,.3)'}}>
        <div style={{position: 'absolute', left: 110, top: 0, bottom: 0, width: 4, background: '#F0A0A0'}} />
        {[160, 500, 840].map(y => <div key={y} style={{position: 'absolute', left: 36, top: y, width: 34, height: 34, borderRadius: '50%', background: '#E9D7B8'}} />)}
      </div>}
      {sao && <svg width={1080} height={1920} style={{position: 'absolute', inset: 0}}>
        <circle cx={540} cy={1700} r={300} fill="#F2B880" /><circle cx={450} cy={1600} r={40} fill="#E59D66" /><circle cx={650} cy={1680} r={28} fill="#E59D66" />
        <g transform={`translate(760,1440) rotate(${Math.sin(f / 20) * 6})`}><path d="M0,-60 L14,-18 L58,-18 L22,8 L36,50 L0,24 L-36,50 L-22,8 L-58,-18 L-14,-18Z" fill="#FFE27A" /></g>
      </svg>}
      {sao && <Char src="xu_tomo" x={430} y={1450} h={300} anim="bob" from="pop" delay={10} />}
      <div style={{position: 'absolute', left: sao ? 120 : 230, top: sao ? 520 : 560, width: sao ? 840 : 700, textAlign: sao ? 'center' : 'left', fontFamily: FONT.trich,
        fontSize: sao ? 66 : 64, lineHeight: sao ? 1.4 : '81px', color: textCol, transform: sao ? undefined : 'rotate(-2deg)', opacity: open}}>
        <span style={{fontSize: 130, lineHeight: '81px', color: MAU.cam, display: 'block', height: 81}}>“</span>
        {words.map((w, i) => { const t = q.s + i * per; const o = ip(f, [t - 2, t + 6], [0, 1]);
          return <span key={i} style={{opacity: o, display: 'inline-block', transform: `translateY(${(1 - o) * 16}px)`, marginRight: 14}}>{w}</span>; })}
        <div style={{marginTop: 30, textAlign: sao ? 'center' : 'right', fontFamily: FONT.tieuDe, fontSize: 42, fontWeight: 700, color: sao ? MAU.vang : MAU.nau, opacity: ip(f, [q.e - 10, q.e + 5], [0, 1])}}>— {sc.sach}</div>
      </div>
      {!sao && <><Glow x={880} y={1600} r={420} color="#FFB45C" op={0.6} id="sach" /><DenDau x={880} y={1720} s={1.1} /></>}
    </Camera>
  </AbsoluteFill>;
};

/** Cảnh kết: logo, câu hỏi (sc.hoi), nhãn sản phẩm (tl.tiep_thi), Đô Xu vẫy tay. */
export const KetChung: React.FC<SceneProps> = ({lines, sc, tl}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const s1 = spring({frame: f - 4, fps, config: {damping: 10}});
  const s2 = spring({frame: f - 22, fps, config: {damping: 11}});
  const s3 = spring({frame: f - Math.round(lines[0].e) - 4, fps, config: {damping: 11}});
  return <AbsoluteFill>
    <Sky c={['#FFE3B3', '#F7B98A', '#E88B78']} />
    <Cloud x={100} y={380} s={1} speed={0.5} /><Cloud x={700} y={300} s={0.7} speed={0.35} />
    <Fireflies n={20} seed="kt" area={[0, 300, 1080, 1500]} color="#FFFFFF" size={0.6} />
    <div style={{position: 'absolute', left: 540, top: 620, transform: `translate(-50%,-50%) scale(${s1 * (1 + Math.sin(f / 9) * .025)}) rotate(${Math.sin(f / 25) * 2}deg)`}}>
      {[0, 1].map(k => { const t = ((f + k * 22) % 44) / 44; return <div key={k} style={{position: 'absolute', inset: -t * 70, borderRadius: '50%', border: '6px solid #FFF6DF', opacity: (1 - t) * .7}} />; })}
      <Img src={staticFile('logo.png')} style={{width: 420, height: 420, borderRadius: '50%', boxShadow: '0 16px 0 rgba(0,0,0,.18)'}} />
    </div>
    <div style={{position: 'absolute', left: 90, top: 900, width: 900, transform: `scale(${s2})`, background: '#FFFBF2', borderRadius: 40, padding: '34px 40px',
      boxShadow: '0 14px 0 rgba(120,60,30,.25)', textAlign: 'center', fontFamily: FONT.tieuDe}}>
      <div style={{fontSize: 64, fontWeight: 800, color: '#7A3B12', lineHeight: 1.15}}>{sc.hoi}</div>
      <div style={{fontSize: 42, fontWeight: 600, color: MAU.reu, marginTop: 14}}>Kể Hiên Rừng Nhỏ nghe dưới bình luận nha 💬</div>
    </div>
    {tl.tiep_thi && <div style={{position: 'absolute', left: 540, top: 1270, transform: `translate(-50%,0) scale(${s3}) rotate(-2deg)`, background: MAU.vang, borderRadius: 24,
      padding: '14px 28px', fontFamily: FONT.tieuDe, fontWeight: 700, fontSize: 36, color: '#5A2E0E', whiteSpace: 'nowrap', border: '4px solid #fff'}}>🛒 {tl.tiep_thi}</div>}
    <Char src="xu_cuoi" x={330} y={1840} h={440} anim="hop" from="bottom" delay={10} />
    <Char src="do_vaytay" x={750} y={1840} h={460} anim="wave" from="bottom" delay={16} flip />
    <Sfx at={2} src={`tap/${tl.id}/sfx_ting.wav`} vol={0.35} />
  </AbsoluteFill>;
};
