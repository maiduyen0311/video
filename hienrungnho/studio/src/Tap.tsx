import React from 'react';
import {AbsoluteFill, Html5Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig, spring} from 'remotion';
import {ip, EIO, FONT, outline, Watermark, Vignette, Paper} from './kit';
import {Timeline, Line, SceneProps} from './types';
import {CANH as TAP03} from './canh/dem-cup-dien';
import {CANH as TAP02} from './canh/trua-he';
import {CANH as TAP01} from './canh/ve-hien';
import './fonts';

const BO_CANH: Record<string, Record<string, React.FC<SceneProps>>> = {tap01: TAP01, tap02: TAP02, tap03: TAP03};
const OV = 14;   // số khung chồng lên nhau khi chuyển cảnh
const KIEU = ['iris', 'slide', 'wipe', 'zoom', 'fade', 'slideUp'] as const;

const Vao: React.FC<{kieu: string; children: React.ReactNode}> = ({kieu, children}) => {
  const f = useCurrentFrame();
  const p = ip(f, [0, OV], [0, 1], EIO);
  let st: React.CSSProperties = {};
  if (kieu === 'fade') st = {opacity: p};
  if (kieu === 'iris') st = {clipPath: `circle(${p * 120}% at 50% 55%)`};
  if (kieu === 'wipe') st = {clipPath: `polygon(0 0, ${p * 220}% 0, ${p * 220 - 60}% 100%, 0 100%)`};
  if (kieu === 'slide') st = {transform: `translateX(${(1 - p) * 100}%) rotate(${(1 - p) * 4}deg)`};
  if (kieu === 'slideUp') st = {transform: `translateY(${(1 - p) * 100}%)`};
  if (kieu === 'zoom') st = {opacity: p, transform: `scale(${1.25 - 0.25 * p})`};
  return <AbsoluteFill style={st}>{children}</AbsoluteFill>;
};

/** Phụ đề: chia cụm ≤ 6 chữ, cụm nảy vào, chữ đang đọc sáng vàng. */
/** Màu chữ đang đọc theo người nói (không ghi ai = giọng kể). */
const MAU_AI: Record<string, string> = {me: '#FFE27A', ba: '#A9E5B4', do: '#9AD8FF', xu: '#FFB3D1'};
const chunks = (lines: Line[]) => {
  const out: {words: Line['words']; s: number; e: number; ai?: string}[] = [];
  for (const L of lines) {
    let cur: Line['words'] = [];
    L.words.forEach((w, i) => {
      cur.push(w);
      const end = /[,.:!?…]$/.test(w.w) && cur.length >= 2;
      if (cur.length >= 6 || end || i === L.words.length - 1) { out.push({words: cur, s: cur[0].s, e: cur[cur.length - 1].e, ai: L.ai}); cur = []; }
    });
  }
  out.forEach((c, i) => { const nx = out[i + 1]; c.e = nx ? Math.min(nx.s, c.e + 12) : c.e + 12; });
  return out;
};

export const PhuDe: React.FC<{lines: Line[]; em?: boolean}> = ({lines, em}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const cs = React.useMemo(() => chunks(lines), [lines]);
  const c = cs.find(c => f >= c.s - 2 && f < c.e);
  if (!c) return null;
  const sp = spring({frame: f - c.s + 2, fps, config: {damping: 12, stiffness: 220}});
  return <div style={{position: 'absolute', left: 60, right: 60, top: 230, textAlign: 'center', transform: `scale(${0.85 + 0.15 * sp}) translateY(${(1 - sp) * 20}px)`, opacity: sp}}>
    <span style={{fontFamily: FONT.tieuDe, fontWeight: 800, fontSize: 74, lineHeight: 1.18}}>
      {c.words.map((w, i) => {
        const on = f >= w.s - 1, now = f >= w.s - 1 && f < w.e;
        return <span key={i} style={{color: em ? (on ? '#FFE3A3' : '#FFFFFF') : now ? MAU_AI[c.ai ?? 'me'] : '#FFFFFF', opacity: em ? 1 : on ? 1 : 0.55, display: 'inline-block', marginRight: 16,
          transform: now && !em ? 'translateY(-6px) scale(1.06)' : undefined, ...outline('#2B1D14', em ? 7 : 12), textShadow: em ? '0 4px 14px rgba(30,15,10,.55)' : undefined}}>{w.w}</span>;
      })}
    </span>
  </div>;
};

/** Lớp màu giấy ấm + hạt phim nhẹ phủ suốt tập: mọi bối cảnh như cùng một cuốn nhật ký. */
export const NhatKy: React.FC = () => {
  const f = useCurrentFrame(); const k = Math.floor(f / 3);
  return <>
    {/* chỉ ấm nhẹ; cảnh quá khứ tự có màu phim xưa (canh/khong-gian.tsx), cảnh hiện tại giữ màu tươi */}
    <AbsoluteFill style={{background: '#E8A862', opacity: .08, mixBlendMode: 'soft-light'}} />
    <AbsoluteFill style={{backgroundImage: `url(${staticFile('hat_phim.png')})`, backgroundPosition: `${(k * 197) % 512}px ${(k * 311) % 512}px`, opacity: .16, mixBlendMode: 'overlay'}} />
  </>;
};

/** ban: bộ cảnh khác cho cùng giọng đọc, vd "3d" → BO_CANH["tap01_3d"]. */
export const Tap: React.FC<{id: string; tl: Timeline | null; ban?: string}> = ({tl, ban}) => {
  const {fps} = useVideoConfig();
  if (!tl) return null;
  const bo = BO_CANH[ban ? `${tl.id}_${ban}` : tl.id];
  const fr = (s: number) => Math.round(s * fps);
  const capLines: Line[] = [];
  const speech: [number, number][] = [];
  tl.scenes.forEach(sc => sc.lines.forEach((l, li) => {
    speech.push([fr(l.start), fr(l.end)]);
    const skip = (sc.trich && li === (sc.qline ?? 1)) || sc.canh === 'KetKenh';
    if (!skip) capLines.push({ai: l.ai, text: l.text, s: fr(l.start), e: fr(l.end), words: l.words.map(w => ({w: w.w, s: fr(w.s), e: fr(w.e)}))});
  }));
  const nhacVol = (f: number) => {
    const talking = speech.some(([a, b]) => f >= a - 6 && f <= b + 10);
    if (tl.nhac === 'nhac_hien') {     // lên xuống từ từ nửa giây, không nhảy bậc
      const xa = Math.min(...speech.map(([a, b]) => f < a ? a - f : f > b ? f - b : 0));
      const k = Math.min(1, Math.max(0, (xa - 4) / 16)); return 0.18 + 0.26 * k * k * (3 - 2 * k);
    }
    return talking ? 0.16 : 0.3;
  };
  return <AbsoluteFill style={{background: '#000'}}>
    {tl.scenes.map((sc, i) => {
      const C = bo[sc.canh];
      const from = Math.max(0, fr(sc.start) - (i ? OV : 0));
      const dur = fr(sc.end) - from + (i < tl.scenes.length - 1 ? OV : 0);
      const lines: Line[] = sc.lines.map(l => ({text: l.text, s: fr(l.start) - from, e: fr(l.end) - from, words: l.words.map(w => ({w: w.w, s: fr(w.s) - from, e: fr(w.e) - from}))}));
      const body = C ? <C dur={dur} lines={lines} sc={sc} tl={tl} /> : <AbsoluteFill style={{background: '#333', color: '#fff', fontSize: 80}}>{sc.canh}?</AbsoluteFill>;
      return <Sequence key={i} from={from} durationInFrames={dur} name={sc.canh}>
        {i === 0 ? body : <Vao kieu={sc.vao ?? KIEU[(i - 1) % KIEU.length]}>{body}</Vao>}
      </Sequence>;
    })}
    {tl.nhac !== 'nhac_hien' && <Paper op={0.05} />}
    <Vignette op={0.35} />
    <Watermark />
    {tl.nhac === 'nhac_hien' && <NhatKy />}
    <PhuDe lines={capLines} em={tl.nhac === 'nhac_hien'} />
    <Html5Audio src={staticFile(`tap/${tl.id}/giong.wav`)} />
    <Html5Audio src={staticFile(`tap/${tl.id}/nhac.wav`)} volume={nhacVol} />
  </AbsoluteFill>;
};
