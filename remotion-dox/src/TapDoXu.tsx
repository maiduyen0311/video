import React from 'react';
import {AbsoluteFill, Audio, OffthreadVideo, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';

export type Sec = {id: string; title: string; year: string; start: number; end: number};
export type Line = {who: 'A' | 'B'; t0: number; t1: number; words: [number, number, string][]};
export type Hud = {fps: number; total: number; secs: Sec[]; lines: Line[]};

const F = "'Segoe UI Black','Segoe UI',sans-serif";
const FS = "'Segoe UI Semibold','Segoe UI',sans-serif";
const BLUE = '#2f7de1', PINK = '#ec4f9a', YELLOW = '#ffd600', GREEN = '#148c46';
const outline = (w: number, c = '#000') => ({WebkitTextStroke: `${w}px ${c}`, paintOrder: 'stroke fill' as const});

const useT = () => {const f = useCurrentFrame(); const {fps} = useVideoConfig(); return {t: f / fps, f, fps};};
const sp = (t: number, t0: number, fps: number, cfg = {damping: 11, stiffness: 170}) => spring({frame: Math.round((t - t0) * fps), fps, config: cfg});

const Logo: React.FC = () => (
  <div style={{position: 'absolute', left: 34, top: 30, height: 62, padding: '0 30px 0 64px', borderRadius: 31, background: 'rgba(255,255,255,.92)',
    border: '4px solid #146e3c', display: 'flex', alignItems: 'center', fontFamily: F, fontSize: 34, color: '#105a32', boxSizing: 'border-box'}}>
    <div style={{position: 'absolute', left: 12, top: 5, width: 44, height: 44, borderRadius: 22, background: '#28a050', display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
      <div style={{width: 22, height: 26, borderRadius: 13, background: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
        <div style={{width: 12, height: 14, borderRadius: 7, background: '#142820'}} /></div></div>
    KHÁM PHÁ VUI
  </div>
);

const YearBadge: React.FC<{s: Sec}> = ({s}) => {
  const {t, fps} = useT();
  if (!s.year) return null;
  const k = sp(t, s.start, fps, {damping: 9, stiffness: 200});
  const wob = Math.sin((t - s.start) * 18) * 8 * Math.exp(-(t - s.start) * 3);
  return (
    <div style={{position: 'absolute', right: 36, top: 30, height: 68, borderRadius: 34, padding: '0 34px 0 72px', background: 'rgba(30,20,60,.9)', border: '4px solid #ffd600',
      display: 'flex', alignItems: 'center', fontFamily: F, fontSize: 40, color: '#fff', transformOrigin: 'right center', transform: `scale(${k}) rotate(${wob}deg)`, boxSizing: 'border-box'}}>
      <div style={{position: 'absolute', left: 18, top: 12, width: 40, height: 40, borderRadius: 20, background: '#fff', border: '4px solid #ffd600', boxSizing: 'border-box'}}>
        <div style={{position: 'absolute', left: 14, top: 4, width: 4, height: 14, background: '#222'}} />
        <div style={{position: 'absolute', left: 16, top: 16, width: 13, height: 3.5, background: '#dc2828', transformOrigin: '0 50%', transform: `rotate(${t * 172}deg)`}} />
      </div>
      {s.year}
    </div>
  );
};

const TitleBanner: React.FC<{s: Sec}> = ({s}) => {
  const {t, fps} = useT();
  if (!s.title) return null;
  const t0 = s.start + 0.15, a = t - t0;
  if (a < 0) return null;
  // vào giữa màn hình nảy lên, 2.5s sau bay lên trên thành nhãn nhỏ
  const pop = sp(t, t0, fps, {damping: 8, stiffness: 150});
  const up = sp(t, t0 + 2.4, fps, {damping: 15, stiffness: 120});
  const y = interpolate(up, [0, 1], [470, 65]);
  const sc = interpolate(up, [0, 1], [1, 0.47]) * pop;
  const rot = (1 - pop) * -8;
  return (
    <div style={{position: 'absolute', left: 960, top: y, transform: `translate(-50%,-50%) scale(${sc}) rotate(${rot}deg)`}}>
      <div style={{padding: '14px 60px', borderRadius: 40, background: GREEN, border: '8px solid #fff', boxShadow: '8px 10px 0 rgba(0,0,0,.35)',
        fontFamily: F, fontSize: 86, color: YELLOW, whiteSpace: 'nowrap', ...outline(10, '#0a3c1e')}}>{s.title}</div>
    </div>
  );
};

const Caption: React.FC<{lines: Line[]}> = ({lines}) => {
  const {t, fps} = useT();
  const ln = lines.find((l) => l.t0 - 0.1 <= t && t <= l.t1 + 0.35);
  if (!ln || !ln.words.length) return null;
  const groups: [number, number, string][][] = []; let g: [number, number, string][] = [];
  for (const w of ln.words) {g.push(w); if (g.length >= 7 || /[.?!,…:]$/.test(w[2])) {groups.push(g); g = [];}}
  if (g.length) groups.push(g);
  let gi = 0; groups.forEach((gr, i) => {if (gr[0][0] - 0.05 <= t) gi = i;});
  const cur = groups[gi];
  const enter = sp(t, Math.max(ln.t0 - 0.1, cur[0][0] - 0.05), fps, {damping: 14, stiffness: 220});
  const out = interpolate(t, [ln.t1 + 0.2, ln.t1 + 0.35], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const isA = ln.who === 'A';
  return (
    <div style={{position: 'absolute', left: 0, right: 0, bottom: 40, display: 'flex', justifyContent: 'center', opacity: out}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 16, padding: '10px 26px', borderRadius: 26, background: 'rgba(0,0,0,.6)',
        transform: `translateY(${(1 - enter) * 40}px) scale(${0.9 + 0.1 * enter})`}}>
        <div style={{background: isA ? BLUE : PINK, color: '#fff', fontFamily: F, fontSize: 40, padding: '2px 18px', borderRadius: 22}}>{isA ? 'Đô' : 'Xu'}</div>
        <div style={{display: 'flex', gap: 16}}>
          {cur.map((w, i) => {
            const on = w[0] <= t, active = w[0] <= t && t < w[1] + 0.08;
            const pk = active ? spring({frame: Math.round((t - w[0]) * fps), fps, config: {damping: 7, stiffness: 300}}) : 0;
            return <span key={i} style={{fontFamily: F, fontSize: 54, color: on ? YELLOW : '#fff', display: 'inline-block',
              transform: `translateY(${-8 * pk}px) scale(${1 + 0.1 * pk})`, ...outline(9)}}>{w[2]}</span>;
          })}
        </div>
      </div>
    </div>
  );
};

export const TapDoXu: React.FC<{code: string; hud: Hud | null}> = ({code, hud}) => {
  const {t} = useT();
  if (!hud) return null;
  const s = hud.secs.find((x) => x.start <= t && t < x.end);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <OffthreadVideo src={staticFile(`${code}/nen.mp4`)} muted />
      <Audio src={staticFile(`${code}/tieng.m4a`)} />
      {s && <><Logo /><YearBadge s={s} /><TitleBanner s={s} /></>}
      {s && <Caption lines={hud.lines} />}
    </AbsoluteFill>
  );
};
