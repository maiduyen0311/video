import React from 'react';
import {AbsoluteFill, Html5Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig, spring} from 'remotion';
import {ip, EIO, FONT, outline, Watermark, Vignette, Paper} from './kit';
import {Timeline, Line, SceneProps} from './types';
import {CANH as TAP03} from './canh/dem-cup-dien';
import {CANH as TAP02} from './canh/trua-he';
import './fonts';

const BO_CANH: Record<string, Record<string, React.FC<SceneProps>>> = {tap02: TAP02, tap03: TAP03};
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
const chunks = (lines: Line[]) => {
  const out: {words: Line['words']; s: number; e: number}[] = [];
  for (const L of lines) {
    let cur: Line['words'] = [];
    L.words.forEach((w, i) => {
      cur.push(w);
      const end = /[,.:!?…]$/.test(w.w) && cur.length >= 2;
      if (cur.length >= 6 || end || i === L.words.length - 1) { out.push({words: cur, s: cur[0].s, e: cur[cur.length - 1].e}); cur = []; }
    });
  }
  out.forEach((c, i) => { const nx = out[i + 1]; c.e = nx ? Math.min(nx.s, c.e + 12) : c.e + 12; });
  return out;
};

const PhuDe: React.FC<{lines: Line[]}> = ({lines}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const cs = React.useMemo(() => chunks(lines), [lines]);
  const c = cs.find(c => f >= c.s - 2 && f < c.e);
  if (!c) return null;
  const sp = spring({frame: f - c.s + 2, fps, config: {damping: 12, stiffness: 220}});
  return <div style={{position: 'absolute', left: 60, right: 60, top: 230, textAlign: 'center', transform: `scale(${0.85 + 0.15 * sp}) translateY(${(1 - sp) * 20}px)`, opacity: sp}}>
    <span style={{fontFamily: FONT.tieuDe, fontWeight: 800, fontSize: 74, lineHeight: 1.18}}>
      {c.words.map((w, i) => {
        const on = f >= w.s - 1, now = f >= w.s - 1 && f < w.e;
        return <span key={i} style={{color: now ? '#FFE27A' : '#FFFFFF', opacity: on ? 1 : 0.55, display: 'inline-block', marginRight: 16,
          transform: now ? 'translateY(-6px) scale(1.06)' : undefined, ...outline('#2B1D14', 12)}}>{w.w}</span>;
      })}
    </span>
  </div>;
};

export const Tap: React.FC<{id: string; tl: Timeline | null}> = ({tl}) => {
  const {fps} = useVideoConfig();
  if (!tl) return null;
  const bo = BO_CANH[tl.id];
  const fr = (s: number) => Math.round(s * fps);
  const capLines: Line[] = [];
  const speech: [number, number][] = [];
  tl.scenes.forEach(sc => sc.lines.forEach((l, li) => {
    speech.push([fr(l.start), fr(l.end)]);
    const skip = (sc.trich && li === (sc.qline ?? 1)) || sc.canh === 'KetKenh';
    if (!skip) capLines.push({text: l.text, s: fr(l.start), e: fr(l.end), words: l.words.map(w => ({w: w.w, s: fr(w.s), e: fr(w.e)}))});
  }));
  const nhacVol = (f: number) => {
    const talking = speech.some(([a, b]) => f >= a - 6 && f <= b + 10);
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
    <Paper op={0.05} />
    <Vignette op={0.35} />
    <Watermark />
    <PhuDe lines={capLines} />
    <Html5Audio src={staticFile(`tap/${tl.id}/giong.wav`)} />
    <Html5Audio src={staticFile(`tap/${tl.id}/nhac.wav`)} volume={nhacVol} />
  </AbsoluteFill>;
};
