// Tập 8 · Chuyến tàu của Xu (Bước chậm lại giữa thế gian vội vã): 5 clip Flow đã cắt bỏ đoạn lỗi + ảnh tĩnh, public/tap/tap08_tau/.
// Mốc giây lấy từ tap08.json (cong-cu/tap08_tieng.py moc), nên đổi giọng thì hình và chữ tự chạy theo.
import React from 'react';
import {AbsoluteFill, Html5Audio, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import {ip, FONT, Vignette, Watermark} from './kit';
import tl from './tap08.json';
import './fonts';

type Tu = [string, number];
const C = tl.cau as unknown as {a: number; b: number; cum: Tu[][]}[];
const fr = (s: number) => Math.round(s * 30), D = 'tap/tap08_tau/';
export const DAI_8 = fr(tl.dai);
/** Giây bắt đầu cụm chữ thứ k của câu i. */
const g = (i: number, k = 0) => C[i].cum[k][0][1];

/** Khung máy: [tâm x, tâm y, độ phóng]. */
type Khung = [number, number, number];
/** `dai`: độ dài clip (giây); clip ngắn hơn cú máy thì chạy chậm lại cho vừa. */
type Shot = {src: string; a: number; k0: Khung; k1: Khung; mo?: number; dai?: number};
const TOAN: Khung = [.5, .5, 1];
const DS: Shot[] = [
  {src: 'c1a.mp4', dai: 3.2, a: 0, k0: TOAN, k1: [.45, .46, 1.05]},
  {src: 'c1b.mp4', dai: 3.23, a: 3, k0: TOAN, k1: [.47, .48, 1.06]},
  {src: '11.jpg', a: C[1].a - .3, k0: [.5, .5, 1.02], k1: [.52, .42, 1.18], mo: 15},
  {src: '02.jpg', a: C[2].a - .5, k0: TOAN, k1: [.5, .42, 1.1], mo: 18},
  {src: '12.jpg', a: C[3].a - .5, k0: [.5, .5, 1.14], k1: [.5, .5, 1.01], mo: 18},
  {src: '03.jpg', a: C[4].a - .3, k0: TOAN, k1: [.5, .56, 1.1], mo: 10},
  {src: 'c2.mp4', dai: 5.5, a: C[7].a - 5.6, k0: [.5, .56, 1.1], k1: [.5, .54, 1.06], mo: 12},
  {src: 'mat', a: C[7].a - .2, k0: [.5, .54, 1.06], k1: [.5, .56, 1.2]},
  {src: '04.jpg', a: C[8].a - .3, k0: [.5, .5, 1.02], k1: [.5, .56, 1.12], mo: 12},
  {src: 'c3a.mp4', dai: 2.65, a: g(9, 4) - .2, k0: [.36, .55, 1.3], k1: [.34, .55, 1.36], mo: 8},
  {src: '04.jpg', a: g(9, 5) - .15, k0: [.7, .57, 1.45], k1: [.72, .57, 1.52], mo: 8},
  {src: 'c3b.mp4', dai: 2.95, a: g(9, 7) - .3, k0: [.5, .54, 1.08], k1: [.5, .52, 1.03], mo: 14},
  {src: '05.jpg', a: C[10].a - .3, k0: [.3, .45, 1.16], k1: [.22, .46, 1.3], mo: 12},
  {src: '05.jpg', a: g(11, 2) - .2, k0: [.6, .5, 1.12], k1: [.68, .44, 1.34], mo: 18},
  {src: '06.jpg', a: C[12].a - .3, k0: [.28, .68, 1.75], k1: [.32, .66, 1.6], mo: 12},
  {src: '06.jpg', a: g(13) - .1, k0: [.4, .55, 1.35], k1: [.5, .5, 1.03], mo: 14},
  {src: '07.jpg', a: g(13, 4) - .15, k0: [.5, .62, 1.3], k1: [.5, .5, 1.06], mo: 10},
  {src: '08.jpg', a: C[14].a - .3, k0: TOAN, k1: [.42, .42, 1.12], mo: 12},
  {src: 'c4.mp4', dai: 3.15, a: g(15, 5) - .5, k0: [.42, .42, 1.12], k1: [.4, .42, 1.2], mo: 14},
  {src: '08_cuoi.jpg', a: g(15, 5) + 2.3, k0: [.4, .42, 1.2], k1: [.38, .42, 1.28], mo: 14},
  {src: '09.jpg', a: C[16].a - .5, k0: [.4, .5, 1.12], k1: [.45, .5, 1.05], mo: 20},
  {src: 'c5.mp4', dai: 4.85, a: g(16, 3) - .3, k0: [.45, .5, 1.05], k1: [.52, .42, 1.14], mo: 14},
  {src: '10.jpg', a: C[17].a - .45, k0: TOAN, k1: [.5, .47, 1.08], mo: 20},
];

/** Xu mở mắt mỉm cười ở ga 1 (hình ghép từ cong-cu/tap08_mo_mat.py): nhắm, hé, mở, rồi chớp mắt một lần. */
const MoMat: React.FC<{st: React.CSSProperties}> = ({st}) => {
  const f = useCurrentFrame(), n = f - 84;
  const mo = f < 10 ? 0 : f < 14 ? 1 : n < 0 || n > 8 ? 2 : n < 2 || n > 5 ? 1 : 3;
  return <>{[0, 1, 2, 3].map(i => <Img key={i} src={staticFile(`${D}mat${i}.jpg`)} style={{...st, opacity: i === mo ? 1 : 0}} />)}</>;
};

const Quay: React.FC<{s: Shot; n: number; giu: number}> = ({s, n, giu}) => {
  const f = useCurrentFrame();
  const v = (i: 0 | 1 | 2) => interpolate(f, [0, n + giu], [s.k0[i], s.k1[i]], {easing: Easing.inOut(Easing.sin), extrapolateRight: 'clamp'});
  const z = v(2), kep = (c: number) => Math.min(1 - .5 / z, Math.max(.5 / z, c));
  const st: React.CSSProperties = {position: 'absolute', width: '100%', height: '100%', objectFit: 'cover'};
  return <AbsoluteFill style={{overflow: 'hidden', opacity: s.mo ? ip(f, [0, s.mo], [0, 1]) : 1}}>
    <AbsoluteFill style={{transformOrigin: '0 0', transform: `translate(${(.5 - kep(v(0)) * z) * 1080}px, ${(.5 - kep(v(1)) * z) * 1920}px) scale(${z})`}}>
      {s.src === 'mat' ? <MoMat st={st} /> : s.dai ? <OffthreadVideo src={staticFile(D + s.src)} muted playbackRate={Math.min(1, (s.dai * 30 - 2) / (n + giu))} style={st} /> : <Img src={staticFile(D + s.src)} style={st} />}
    </AbsoluteFill>
  </AbsoluteFill>;
};

const BONG = '0 2px 4px rgba(25,14,8,.95), 0 0 14px rgba(25,14,8,.85), 0 0 36px rgba(25,14,8,.6)', VANG = '#FFD75E';
const VIEN: React.CSSProperties = {WebkitTextStroke: '9px #1E120B', paintOrder: 'stroke fill'};

/** Phụ đề: từng cụm 3 đến 6 chữ, chữ đang đọc tô vàng. */
const CO_PHU_DE = [1, 2, 3, 5, 9, 11, 13, 15, 16];
const PhuDe: React.FC = () => {
  const t = useCurrentFrame() / 30;
  for (const i of CO_PHU_DE) for (let k = 0; k < C[i].cum.length - (i === 2 ? 1 : 0); k++) {
    const c = C[i].cum[k], a = c[0][1] - .05, b = k + 1 < C[i].cum.length ? g(i, k + 1) - .05 : C[i].b + .35;
    if (t < a || t >= b) continue;
    const den = c.filter(w => w[1] <= t + .03).length - 1;
    return <div style={{position: 'absolute', left: 60, right: 60, top: 1175, textAlign: 'center', fontFamily: FONT.tieuDe, fontWeight: 800, fontSize: Math.min(70, 70 * 26 / c.map(w => w[0]).join(' ').length), whiteSpace: 'nowrap', lineHeight: 1.25, opacity: ip(t, [a, a + .12], [0, 1]), ...VIEN}}>
      {c.map(([w], j) => <span key={j} style={{color: j === Math.max(0, den) ? VANG : '#fff'}}>{w} </span>)}
    </div>;
  }
  return null;
};

/** Chữ lớn nửa trên: mỗi dòng là [chữ, tô vàng]; `a` là giây hiện của từng dòng. */
const ChuLon: React.FC<{tu: number; den: number; dong: [string, boolean, number][]; top: number; co: number; nguon?: string; nhanh?: boolean}> = ({tu, den, dong, top, co, nguon, nhanh}) => {
  const t = useCurrentFrame() / 30; if (t < tu || t >= den) return null;
  const v = (s: number) => nhanh ? 1 : ip(t, [s, s + .5], [0, 1]), ra = ip(t, [den - .35, den], [1, 0]);
  return <AbsoluteFill style={{opacity: ra}}>
    <AbsoluteFill style={{background: 'linear-gradient(rgba(28,17,10,.62) 0%, rgba(28,17,10,.5) 28%, rgba(28,17,10,0) 48%)', opacity: v(tu)}} />
    <div style={{position: 'absolute', left: 50, right: 50, top, textAlign: 'center', fontFamily: FONT.trich, fontWeight: 600, fontSize: co, lineHeight: 1.3, textShadow: BONG}}>
      {dong.map(([w, vang, s], i) => <div key={i} style={{color: vang ? VANG : '#fff', fontWeight: vang ? 700 : 600, opacity: v(s)}}>{w}</div>)}
      {nguon && <div style={{marginTop: 18, fontFamily: FONT.tieuDe, fontWeight: 700, fontSize: 42, color: '#FFE9C2', opacity: v(dong[1][2])}}>{nguon}</div>}
    </div>
  </AbsoluteFill>;
};

/** Năm hình bấm trên vé, giống tấm vé ở cảnh cuối: trăng, lửa, đường ray, hoa, tim. */
const HINH = [
  <path d="M26 5a15 15 0 1 0 9 24A14 14 0 0 1 26 5z" />,
  <path d="M20 3c2 8 11 11 11 21a11 11 0 0 1-22 0c0-5 3-7 5-11 1 3 2 4 4 5 1-5 0-10 2-15z" />,
  <rect x="4" y="17" width="32" height="6" rx="3" />,
  <g>{[0, 72, 144, 216, 288].map(r => <ellipse key={r} cx="20" cy="10" rx="6" ry="8" transform={`rotate(${r} 20 20)`} />)}</g>,
  <path d="M20 35C6 25 4 18 4 13a8 8 0 0 1 16-2 8 8 0 0 1 16 2c0 5-2 12-16 22z" />,
];
const TEN = ['Nghỉ ngơi', 'Những mối quan hệ', 'Tương lai', 'Cuộc sống', 'Tình yêu'];
const Ve: React.FC<{n: number}> = ({n}) => {
  const i = [4, 8, 10, 12, 14][n], t = useCurrentFrame() / 30, a = C[i].a - .3, b = C[i + 1].a + .5;
  if (t < a || t > b) return null;
  const bam = C[i].a - .16, nay = ip(t, [bam - .06, bam, bam + .16], [0, 1, 0]);
  return <div style={{position: 'absolute', left: 150, width: 780, top: 215, opacity: ip(t, [a, a + .12, b - .3, b], [0, 1, 1, 0]), transform: `translateY(${ip(t, [a, a + .2], [-30, 0], Easing.out(Easing.cubic))}px) rotate(-1.5deg) scale(${1 - .04 * nay})`, filter: 'drop-shadow(0 10px 22px rgba(40,22,10,.45))'}}>
    <div style={{background: '#FBF0D9', padding: '22px 40px 26px', textAlign: 'center', color: '#6B3A22', fontFamily: FONT.tieuDe,
      WebkitMaskImage: 'radial-gradient(circle 26px at 0 50%, transparent 97%, #000), radial-gradient(circle 26px at 100% 50%, transparent 97%, #000)', WebkitMaskComposite: 'source-in', maskComposite: 'intersect'}}>
      <div style={{fontWeight: 700, fontSize: 40, lineHeight: 1.1, color: '#C0603A', letterSpacing: 4}}>GA {n + 1}</div>
      <div style={{fontWeight: 800, fontSize: 74, lineHeight: 1.15, whiteSpace: 'nowrap'}}>{TEN[n]}</div>
      <div style={{display: 'flex', justifyContent: 'center', gap: 34, marginTop: 10}}>
        {HINH.map((h, k) => { const da = k < n || (k === n && t >= bam);
          return <svg key={k} width={46} height={46} viewBox="0 0 40 40" style={{transform: `scale(${k === n ? 1 + .5 * nay : 1})`}} fill={da ? (k === n ? '#D9622F' : '#8A5A3C') : 'none'} stroke={da ? 'none' : '#CDB48F'} strokeWidth={2}>{h}</svg>; })}
      </div>
    </div>
  </div>;
};

/** Tên sách trên bức tường trống của cảnh đọc sách. Có ảnh bìa thật thì thay khối này bằng ảnh bìa. */
const TenSach: React.FC = () => {
  const t = useCurrentFrame() / 30, a = g(2, 2) + .3, b = C[3].a - .5; if (t < a - .2 || t > b) return null;
  const v = (s: number) => ip(t, [s, s + .5], [0, 1]);
  return <div style={{position: 'absolute', left: 0, right: 0, top: 205, textAlign: 'center', color: '#5A301C', opacity: ip(t, [b - .4, b], [1, 0]), textShadow: '0 0 18px rgba(255,246,225,.95), 0 0 40px rgba(255,246,225,.9)'}}>
    <div style={{fontFamily: FONT.trich, fontWeight: 700, fontSize: 92, lineHeight: 1.2, opacity: v(a - .1)}}>Bước chậm lại</div>
    <div style={{fontFamily: FONT.trich, fontWeight: 600, fontSize: 68, lineHeight: 1.3, opacity: v(a + .8)}}>giữa thế gian vội vã</div>
    <div style={{fontFamily: FONT.tieuDe, fontWeight: 700, fontSize: 44, color: '#B4552F', marginTop: 8, opacity: v(a + 1.5)}}>Hae Min</div>
  </div>;
};

export const Tap8: React.FC = () => {
  const t = useCurrentFrame() / 30, het = tl.dai;
  return <AbsoluteFill style={{background: '#000'}}>
    {DS.map((s, i) => {
      const n = fr(i + 1 < DS.length ? DS[i + 1].a : het) - fr(s.a), giu = i + 1 < DS.length ? DS[i + 1].mo ?? 0 : 0;
      return <Sequence key={i} from={fr(s.a)} durationInFrames={n + giu}><Quay s={s} n={n} giu={giu} /></Sequence>;
    })}
    <Vignette op={.2} />
    <ChuLon nhanh tu={0} den={C[1].a - .25} top={225} co={76} dong={[['Ta giỏi chạy theo mọi thứ,', false, 0], ['giỏi đến mức, quên mất', false, 0], ['cả mình đang thở ra sao.', true, 0]]} />
    <TenSach />
    {TEN.map((_, n) => <Ve key={n} n={n} />)}
    <ChuLon tu={C[6].a} den={C[8].a - .3} top={235} co={74} nguon="Hae Min" dong={[['“Nếu bạn nghỉ ngơi,', false, C[7].a - .1], ['thế gian này cũng sẽ', false, g(7, 1) - .1], ['nghỉ theo.”', true, g(7, 1) + .9]]} />
    <ChuLon tu={C[17].a - .1} den={het + 1} top={235} co={84} dong={[['Còn bạn thì sao?', false, C[17].a - .1], ['Hôm nay, bạn muốn', false, g(17, 1)], ['xuống ga nào?', true, g(17, 2) + .5]]} />
    <PhuDe />
    <Watermark />
    <Html5Audio src={staticFile(D + 'tieng.wav')} />
    <AbsoluteFill style={{background: '#000', opacity: ip(t, [het - .5, het], [0, 1])}} />
  </AbsoluteFill>;
};
