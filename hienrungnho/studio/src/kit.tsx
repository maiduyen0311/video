// Bộ đồ nghề vẽ 2D cho Hiên Rừng Nhỏ: nền, thiên nhiên, nhà cửa, nhân vật, chữ.
import React from 'react';
import {AbsoluteFill, Easing, Img, interpolate, random, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

export const W = 1080, H = 1920;
export const FONT = {tieuDe: 'Baloo2', trich: 'LoraItalic', tay: 'PatrickHand', vui: 'Pangolin'};
export const MAU = {kem: '#FFF6E5', vang: '#FFD36E', cam: '#F59E5B', do: '#E8574A', xanhLa: '#6DBE6A', reu: '#3E7B4F',
  nau: '#8A5A3C', dem1: '#141B3D', dem2: '#2B2F6B', dem3: '#5B4B8A', dat: '#C99A6B'};

export const ip = (f: number, i: number[], o: number[], e?: (t: number) => number) =>
  interpolate(f, i, o, {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: e});
export const EO = Easing.out(Easing.cubic), EIO = Easing.inOut(Easing.cubic), EB = Easing.out(Easing.back(1.6));
export const useSpr = (delay = 0, cfg: any = {damping: 12, stiffness: 120}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  return spring({frame: f - delay, fps, config: cfg});
};
export const rnd = (s: string | number) => random(s);

// ---------------- Khung & máy quay ----------------
/** Máy quay: phóng/dời chậm suốt cảnh + chút trôi nhẹ như cầm tay. */
export const Camera: React.FC<{dur: number; z?: [number, number]; x?: [number, number]; y?: [number, number]; drift?: number; children: React.ReactNode}> =
  ({dur, z = [1, 1.08], x = [0, 0], y = [0, 0], drift = 1, children}) => {
    const f = useCurrentFrame();
    const p = ip(f, [0, dur], [0, 1], EIO);
    const s = z[0] + (z[1] - z[0]) * p;
    const tx = x[0] + (x[1] - x[0]) * p + Math.sin(f / 37) * 4 * drift;
    const ty = y[0] + (y[1] - y[0]) * p + Math.cos(f / 43) * 3 * drift;
    return <AbsoluteFill style={{transform: `translate(${tx}px,${ty}px) scale(${s})`, transformOrigin: '50% 55%'}}>{children}</AbsoluteFill>;
  };

export const Layer: React.FC<{parallax?: number; children: React.ReactNode; style?: React.CSSProperties}> = ({parallax = 0, children, style}) => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{transform: `translateX(${-f * parallax}px)`, ...style}}>{children}</AbsoluteFill>;
};

export const Svg: React.FC<{children: React.ReactNode; style?: React.CSSProperties; vb?: string}> = ({children, style, vb}) =>
  <svg width={W} height={H} viewBox={vb ?? `0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible', ...style}}>{children}</svg>;

// ---------------- Bầu trời ----------------
export const Sky: React.FC<{c: string[]; stops?: number[]}> = ({c, stops}) =>
  <AbsoluteFill style={{background: `linear-gradient(180deg, ${c.map((k, i) => `${k} ${stops ? stops[i] : (i / (c.length - 1)) * 100}%`).join(',')})`}} />;

export const Stars: React.FC<{n?: number; seed?: string; yMax?: number; size?: number; delayIn?: number}> = ({n = 70, seed = 's', yMax = 1100, size = 1, delayIn = 0}) => {
  const f = useCurrentFrame();
  return <Svg>{Array.from({length: n}).map((_, i) => {
    const x = rnd(seed + 'x' + i) * W, y = rnd(seed + 'y' + i) * yMax, r = (1.5 + rnd(seed + 'r' + i) * 3.2) * size;
    const tw = 0.55 + 0.45 * Math.sin(f / (8 + rnd(seed + 't' + i) * 14) + i);
    const appear = ip(f, [delayIn + i * 0.6, delayIn + i * 0.6 + 10], [0, 1]);
    const big = rnd(seed + 'b' + i) > 0.9;
    return <g key={i} opacity={tw * appear} transform={`translate(${x},${y})`}>
      {big ? <path d={`M0,${-r * 3} L${r * .7},${-r * .7} L${r * 3},0 L${r * .7},${r * .7} L0,${r * 3} L${-r * .7},${r * .7} L${-r * 3},0 L${-r * .7},${-r * .7}Z`} fill="#FFF7D6" />
        : <circle r={r} fill="#FFF7D6" />}
    </g>;
  })}</Svg>;
};

export const Moon: React.FC<{x: number; y: number; r?: number}> = ({x, y, r = 85}) => {
  const f = useCurrentFrame(); const g = 1 + Math.sin(f / 25) * 0.04;
  return <Svg>
    <defs><radialGradient id="moonGlow"><stop offset="0%" stopColor="#FFF4C2" stopOpacity={0.55} /><stop offset="100%" stopColor="#FFF4C2" stopOpacity={0} /></radialGradient></defs>
    <circle cx={x} cy={y} r={r * 3.2 * g} fill="url(#moonGlow)" />
    <circle cx={x} cy={y} r={r} fill="#FFF3C4" />
    <circle cx={x - r * .3} cy={y - r * .2} r={r * .16} fill="#F1E1A6" /><circle cx={x + r * .32} cy={y + r * .25} r={r * .11} fill="#F1E1A6" /><circle cx={x + r * .1} cy={y - r * .45} r={r * .07} fill="#F1E1A6" />
  </Svg>;
};

export const Sun: React.FC<{x: number; y: number; r?: number}> = ({x, y, r = 90}) => {
  const f = useCurrentFrame();
  return <Svg><g transform={`translate(${x},${y}) rotate(${f * 0.4})`}>
    {Array.from({length: 12}).map((_, i) => <rect key={i} x={-6} y={-r * 1.75} width={12} height={r * .45} rx={6} fill="#FFD36E" opacity={0.8} transform={`rotate(${i * 30})`} />)}
    <circle r={r} fill="#FFC94D" /><circle r={r * .82} fill="#FFD86E" />
  </g></Svg>;
};

export const Cloud: React.FC<{x: number; y: number; s?: number; speed?: number; color?: string; op?: number}> = ({x, y, s = 1, speed = 0.4, color = '#fff', op = 1}) => {
  const f = useCurrentFrame();
  const xx = ((x + f * speed + 400) % (W + 800)) - 400;
  return <Svg><g transform={`translate(${xx},${y + Math.sin(f / 40 + x) * 6}) scale(${s})`} opacity={op}>
    <ellipse cx={0} cy={30} rx={150} ry={42} fill={color} /><circle cx={-55} cy={10} r={55} fill={color} /><circle cx={20} cy={-10} r={72} fill={color} /><circle cx={85} cy={18} r={48} fill={color} />
  </g></Svg>;
};

/** Đom đóm / bụi sáng lơ lửng. */
export const Fireflies: React.FC<{n?: number; seed?: string; area?: [number, number, number, number]; color?: string; size?: number}> =
  ({n = 30, seed = 'ff', area = [0, 700, W, 1800], color = '#F6FF9E', size = 1}) => {
    const f = useCurrentFrame();
    return <Svg><defs><radialGradient id={'ffg' + seed}><stop offset="0%" stopColor={color} /><stop offset="35%" stopColor={color} stopOpacity={0.45} /><stop offset="100%" stopColor={color} stopOpacity={0} /></radialGradient></defs>
      {Array.from({length: n}).map((_, i) => {
        const bx = area[0] + rnd(seed + i) * (area[2] - area[0]), by = area[1] + rnd(seed + 'y' + i) * (area[3] - area[1]);
        const x = bx + Math.sin(f / (25 + i % 7 * 5) + i) * 40 + Math.sin(f / 61 + i * 3) * 25;
        const y = by + Math.cos(f / (30 + i % 5 * 6) + i * 2) * 35;
        const on = 0.35 + 0.65 * Math.max(0, Math.sin(f / (9 + i % 4 * 3) + i * 1.7));
        return <circle key={i} cx={x} cy={y} r={26 * size} fill={`url(#ffg${seed})`} opacity={on} />;
      })}</Svg>;
  };

export const Glow: React.FC<{x: number; y: number; r: number; color?: string; op?: number; flicker?: boolean; id?: string}> =
  ({x, y, r, color = '#FFC56B', op = 1, flicker = true, id = 'g'}) => {
    const f = useCurrentFrame();
    const k = flicker ? 1 + Math.sin(f / 3.1) * 0.025 + Math.sin(f / 7.3) * 0.03 : 1;
    return <Svg><defs><radialGradient id={'glow' + id}><stop offset="0%" stopColor={color} stopOpacity={0.85} /><stop offset="45%" stopColor={color} stopOpacity={0.32} /><stop offset="100%" stopColor={color} stopOpacity={0} /></radialGradient></defs>
      <circle cx={x} cy={y} r={r * k} fill={`url(#glow${id})`} opacity={op} style={{mixBlendMode: 'screen'}} /></Svg>;
  };

export const Hills: React.FC<{y: number; color: string; amp?: number; seed?: number; parallax?: number}> = ({y, color, amp = 60, seed = 1, parallax = 0}) => {
  const f = useCurrentFrame(); const off = -f * parallax;
  let d = `M${-200 + off % 400},${H} L${-200 + off % 400},${y}`;
  for (let x = -200; x <= W + 600; x += 100) d += ` Q${x + 50 + off % 400},${y - amp * (0.6 + 0.4 * Math.sin(x / 170 + seed))} ${x + 100 + off % 400},${y - amp * 0.3 * Math.cos(x / 230 + seed)}`;
  d += ` L${W + 600},${H}Z`;
  return <Svg><path d={d} fill={color} /></Svg>;
};

export const Grass: React.FC<{y: number; color?: string; n?: number; h?: number; seed?: string}> = ({y, color = '#3F7D46', n = 60, h = 60, seed = 'gr'}) => {
  const f = useCurrentFrame();
  return <Svg>{Array.from({length: n}).map((_, i) => {
    const x = (i / n) * (W + 40) - 20 + rnd(seed + i) * 12, hh = h * (0.6 + rnd(seed + 'h' + i) * 0.7);
    const sw = Math.sin(f / 18 + i * 0.6) * 10;
    return <path key={i} d={`M${x - 7},${y} Q${x + sw * .5},${y - hh * .6} ${x + sw},${y - hh} Q${x + 3},${y - hh * .5} ${x + 7},${y}Z`} fill={color} />;
  })}</Svg>;
};

export const Palm: React.FC<{x: number; y: number; s?: number; flip?: boolean; dark?: boolean}> = ({x, y, s = 1, flip, dark}) => {
  const f = useCurrentFrame(); const sw = Math.sin(f / 30 + x) * 4;
  const trunk = dark ? '#2A2540' : '#9B6B43', leaf = dark ? '#1F2A3A' : '#4E9A50';
  return <Svg><g transform={`translate(${x},${y}) scale(${flip ? -s : s},${s})`}>
    <path d="M0,0 C20,-150 -10,-300 30,-460" stroke={trunk} strokeWidth={34} fill="none" strokeLinecap="round" />
    <g transform={`translate(30,-460) rotate(${sw})`}>
      {[-150, -110, -60, -20, 20, 60, 105, 150].map((a, i) => <path key={i} transform={`rotate(${a})`} d="M0,0 C60,-30 140,-20 210,30 C140,0 60,0 0,8Z" fill={leaf} />)}
      <circle cx={-8} cy={14} r={14} fill={dark ? '#2A2540' : '#7A5A2E'} /><circle cx={12} cy={18} r={14} fill={dark ? '#2A2540' : '#6B4E28'} />
    </g></g></Svg>;
};

// ---------------- Nhà cửa, đồ vật ----------------
export const NhaQue: React.FC<{x: number; y: number; s?: number; wall?: string; roof?: string; lit?: number; dark?: boolean; win?: string}> =
  ({x, y, s = 1, wall = '#F2D9A6', roof = '#C4573F', lit = 0, dark, win = '#FFD27A'}) => {
    const w2 = dark ? '#3A3560' : wall, r2 = dark ? '#2A2447' : roof;
    return <Svg><g transform={`translate(${x},${y}) scale(${s})`}>
      <rect x={-170} y={-230} width={340} height={230} fill={w2} />
      <path d="M-215,-225 L0,-370 L215,-225Z" fill={r2} />
      {[0, 1, 2, 3].map(i => <line key={i} x1={-200 + i * 20} y1={-235 + i * 0} x2={200 - i * 0} y2={-235} stroke="rgba(0,0,0,.12)" strokeWidth={4} />)}
      <rect x={-45} y={-140} width={90} height={140} fill={dark ? '#1C1838' : '#7A4A2E'} rx={4} />
      <rect x={-140} y={-170} width={70} height={70} fill={lit ? win : (dark ? '#151230' : '#6E8FB0')} opacity={lit ? 0.4 + 0.6 * lit : 1} />
      <rect x={70} y={-170} width={70} height={70} fill={lit ? win : (dark ? '#151230' : '#6E8FB0')} opacity={lit ? 0.4 + 0.6 * lit : 1} />
      <path d="M-140,-135 H-70 M-105,-170 V-100 M70,-135 H140 M105,-170 V-100" stroke={dark ? '#2A2447' : '#5A3A22'} strokeWidth={5} />
    </g></Svg>;
  };

/** Đèn dầu (đèn Hoa Kỳ): đế, bầu dầu, bóng thủy tinh, ngọn lửa lay. */
export const DenDau: React.FC<{x: number; y: number; s?: number; lit?: number}> = ({x, y, s = 1, lit = 1}) => {
  const f = useCurrentFrame(); const fl = Math.sin(f / 2.3) * 0.08 + Math.sin(f / 5.1) * 0.06;
  return <Svg><g transform={`translate(${x},${y}) scale(${s})`}>
    <ellipse cx={0} cy={0} rx={48} ry={12} fill="#7A4E2B" />
    <path d="M-38,-4 C-48,-40 -30,-70 0,-72 C30,-70 48,-40 38,-4Z" fill="#B9D7C8" opacity={0.85} />
    <path d="M-26,-30 C-30,-50 -18,-64 0,-64 C18,-64 30,-50 26,-30Z" fill="#E9B44C" opacity={0.75} />
    <rect x={-14} y={-88} width={28} height={18} fill="#A87A3C" rx={3} />
    <path d="M-20,-88 C-34,-130 -24,-170 -14,-190 L14,-190 C24,-170 34,-130 20,-88Z" fill="#E7F3F6" opacity={0.45} stroke="#fff" strokeOpacity={0.6} strokeWidth={2} />
    <g opacity={lit} transform={`translate(0,-96) scale(${1 + fl},${1 - fl * 0.5 + lit * 0.05})`}>
      <path d="M0,-52 C14,-30 14,-8 0,0 C-14,-8 -14,-30 0,-52Z" fill="#FFB347" />
      <path d="M0,-34 C7,-20 7,-6 0,0 C-7,-6 -7,-20 0,-34Z" fill="#FFF1B0" />
    </g>
  </g></Svg>;
};

/** Chõng tre. */
export const Chong: React.FC<{x: number; y: number; s?: number; dark?: boolean}> = ({x, y, s = 1, dark}) => {
  const c1 = dark ? '#8C7A4E' : '#D9B26A', c2 = dark ? '#6E5E3A' : '#B98E45';
  return <Svg><g transform={`translate(${x},${y}) scale(${s})`}>
    <path d="M-280,0 L280,0 L250,-60 L-250,-60Z" fill={c1} />
    {Array.from({length: 13}).map((_, i) => <line key={i} x1={-250 + i * 41.6} y1={-60} x2={-280 + i * 46.6} y2={0} stroke={c2} strokeWidth={5} />)}
    <rect x={-280} y={0} width={560} height={16} fill={c2} rx={8} />
    {[-255, -170, 170, 255].map((lx, i) => <rect key={i} x={lx - 9} y={10} width={18} height={95} fill={c2} rx={6} />)}
  </g></Svg>;
};

/** Tivi đời cũ (màn lồi, chân, ăng-ten râu). */
export const TiviCu: React.FC<{x: number; y: number; s?: number; on?: number}> = ({x, y, s = 1, on = 1}) => {
  const f = useCurrentFrame();
  const cols = ['#7FD3FF', '#FFB4D6', '#B9F5A5', '#FFE08A'];
  const c = cols[Math.floor(f / 9) % 4];
  return <Svg><g transform={`translate(${x},${y}) scale(${s})`}>
    <line x1={-20} y1={-160} x2={-90} y2={-260} stroke="#555" strokeWidth={6} /><line x1={20} y1={-160} x2={80} y2={-270} stroke="#555" strokeWidth={6} />
    <rect x={-170} y={-160} width={340} height={260} rx={30} fill="#7B5236" /><rect x={-150} y={-140} width={240} height={200} rx={40} fill="#222" />
    <rect x={-140} y={-130} width={220} height={180} rx={36} fill={c} opacity={on} />
    {on > 0.5 && [0, 1, 2, 3, 4, 5].map(i => <rect key={i} x={-140} y={-130 + ((f * 4 + i * 34) % 180)} width={220} height={5} fill="#fff" opacity={0.12} />)}
    <circle cx={125} cy={-90} r={14} fill="#C9A27A" /><circle cx={125} cy={-45} r={14} fill="#C9A27A" />
    {[0, 1, 2, 3].map(i => <rect key={i} x={107} y={0 + i * 14} width={36} height={6} fill="#5A3A22" />)}
    <rect x={-150} y={100} width={20} height={50} fill="#5A3A22" /><rect x={130} y={100} width={20} height={50} fill="#5A3A22" />
  </g></Svg>;
};

export const QuatMo: React.FC<{x: number; y: number; s?: number; swing?: boolean}> = ({x, y, s = 1, swing = true}) => {
  const f = useCurrentFrame(); const a = swing ? Math.sin(f / 6) * 22 : 0;
  return <Svg><g transform={`translate(${x},${y}) rotate(${a}) scale(${s})`}>
    <rect x={-8} y={0} width={16} height={110} rx={6} fill="#8A6235" />
    <path d="M-95,0 C-105,-120 105,-120 95,0 Q0,25 -95,0Z" fill="#D8B77A" /><path d="M-60,-10 C-50,-70 50,-70 60,-10" stroke="#B48E52" strokeWidth={5} fill="none" />
  </g></Svg>;
};

// ---------------- Nhân vật ----------------
export type Anim = 'bob' | 'hop' | 'wave' | 'shake' | 'sway' | 'still' | 'jump';
/** Nhân vật cắt từ tấm sheet: có hơi thở, nhún, nhảy, run; vào cảnh bằng lò xo. */
export const Char: React.FC<{src: string; x: number; y: number; h: number; anim?: Anim; flip?: boolean; delay?: number;
  from?: 'bottom' | 'left' | 'right' | 'pop' | 'none'; shadow?: boolean; tint?: number; rot?: number; op?: number}> =
  ({src, x, y, h, anim = 'bob', flip, delay = 0, from = 'pop', shadow = true, tint = 0, rot = 0, op = 1}) => {
    const f = useCurrentFrame(); const {fps} = useVideoConfig();
    const sp = spring({frame: f - delay, fps, config: {damping: 11, stiffness: 140, mass: 0.8}});
    const t = f - delay;
    let dx = 0, dy = 0, r = rot, sx = 1, sy = 1;
    if (anim === 'bob' || anim === 'wave') { sy = 1 + Math.sin(t / 11) * 0.015; sx = 1 - Math.sin(t / 11) * 0.008; r += Math.sin(t / 23) * 1.4; }
    if (anim === 'sway') { r += Math.sin(t / 14) * 4; }
    if (anim === 'hop') { const p = (t % 26) / 26; dy = -Math.abs(Math.sin(p * Math.PI)) * h * 0.08; sy = 1 + (p < 0.1 || p > 0.9 ? -0.05 : 0.02); }
    if (anim === 'jump') { const p = (t % 40) / 40; dy = -Math.max(0, Math.sin(p * Math.PI * 1.25)) * h * 0.22; r += Math.sin(p * Math.PI * 2) * 4; }
    if (anim === 'shake') { dx = Math.sin(t * 2.7) * 4; r += Math.sin(t * 3.1) * 1.5; }
    let ex = 0, ey = 0, es = 1;
    if (from === 'bottom') ey = (1 - sp) * h * 1.1;
    if (from === 'left') ex = -(1 - sp) * 900;
    if (from === 'right') ex = (1 - sp) * 900;
    if (from === 'pop') es = sp;
    const shadowK = 1 + dy / (h * 0.5);
    return <div style={{position: 'absolute', left: x + ex, top: y + ey, opacity: op}}>
      {shadow && <div style={{position: 'absolute', left: -h * 0.18 * shadowK, top: -h * 0.03, width: h * 0.36 * shadowK, height: h * 0.06, borderRadius: '50%', background: 'rgba(0,0,0,.22)', filter: 'blur(4px)', transform: `scale(${es})`}} />}
      <Img src={staticFile(`nv/${src}.png`)} style={{position: 'absolute', height: h, left: 0, bottom: 0,
        transform: `translate(-50%, ${dy}px) translateX(${dx}px) rotate(${r}deg) scale(${(flip ? -1 : 1) * sx * es}, ${sy * es})`, transformOrigin: '50% 100%',
        filter: tint ? `brightness(${1 - tint * 0.55}) saturate(${1 - tint * 0.3}) sepia(${tint * 0.25})` : undefined}} />
    </div>;
  };

/** Người lớn vẽ dạng bóng (má, ba, bà ngoại, hàng xóm) — giữ trọng tâm vào 2 bé. */
export const Bong: React.FC<{x: number; y: number; s?: number; kieu?: 'ba' | 'ma' | 'ngoai' | 'hang' | 'tron'; color?: string; flip?: boolean; ngoi?: boolean}> =
  ({x, y, s = 1, kieu = 'ma', color = '#2A2447', flip, ngoi}) => {
    const f = useCurrentFrame(); const b = Math.sin(f / 13 + x) * 2;
    return <Svg><g transform={`translate(${x},${y + b}) scale(${flip ? -s : s},${s})`} fill={color}>
      {ngoi ? <path d="M-60,0 C-70,-120 -50,-200 0,-210 C50,-200 70,-120 60,0 L120,0 L120,30 L-60,30Z" /> : <path d="M-55,0 L-60,-200 C-60,-250 60,-250 60,-200 L55,0Z" />}
      <circle cx={0} cy={ngoi ? -250 : -290} r={48} />
      {kieu === 'ma' && <ellipse cx={-30} cy={ngoi ? -270 : -310} rx={26} ry={22} />}
      {kieu === 'ngoai' && <><ellipse cx={0} cy={ngoi ? -300 : -340} rx={34} ry={22} /><path d={`M-70,${ngoi ? -40 : -60} Q-100,${ngoi ? -100 : -130} -60,${ngoi ? -150 : -190}`} stroke={color} strokeWidth={22} fill="none" strokeLinecap="round" /></>}
      {kieu === 'ba' && <path d={`M-58,${-300} Q0,${-360} 58,${-300} Z`} />}
      {kieu === 'hang' && <path d={`M-75,${-300} L0,${-360} L75,${-300}Z`} />}
    </g></Svg>;
  };

// ---------------- Chữ ----------------
export const outline = (c = '#2B1D14', w = 10): React.CSSProperties => ({WebkitTextStroke: `${w}px ${c}`, paintOrder: 'stroke fill'} as any);

/** Chữ tượng thanh bật ra kiểu truyện tranh. */
export const Pop: React.FC<{text: string; x: number; y: number; delay?: number; size?: number; color?: string; rot?: number; dur?: number}> =
  ({text, x, y, delay = 0, size = 90, color = '#FFE066', rot = -8, dur = 60}) => {
    const f = useCurrentFrame(); const {fps} = useVideoConfig();
    const s = spring({frame: f - delay, fps, config: {damping: 8, stiffness: 200}});
    const out = ip(f, [delay + dur - 8, delay + dur], [1, 0]);
    if (f < delay) return null;
    return <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) rotate(${rot + Math.sin((f - delay) / 4) * 2}deg) scale(${s})`,
      fontFamily: FONT.tieuDe, fontWeight: 800, fontSize: size, color, opacity: out, whiteSpace: 'nowrap', ...outline('#2B1D14', size / 7)}}>{text}</div>;
  };

/** Bong bóng thoại. */
export const Bubble: React.FC<{text: string; x: number; y: number; delay?: number; size?: number; tail?: 'left' | 'right' | 'none'}> =
  ({text, x, y, delay = 0, size = 46, tail = 'left'}) => {
    const f = useCurrentFrame(); const {fps} = useVideoConfig();
    const s = spring({frame: f - delay, fps, config: {damping: 10, stiffness: 180}});
    if (f < delay) return null;
    return <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-100%) scale(${s}) translateY(${Math.sin(f / 12) * 3}px)`, transformOrigin: '50% 100%'}}>
      <div style={{background: '#fff', borderRadius: 40, padding: '14px 30px', fontFamily: FONT.tieuDe, fontWeight: 700, fontSize: size, color: '#3A2A1E', whiteSpace: 'nowrap', boxShadow: '0 8px 0 rgba(0,0,0,.15)'}}>{text}</div>
      {tail !== 'none' && <div style={{position: 'absolute', bottom: -18, [tail === 'left' ? 'left' : 'right']: 40, width: 0, height: 0, borderLeft: '16px solid transparent', borderRight: '16px solid transparent', borderTop: '24px solid #fff'} as any} />}
    </div>;
  };

export const LaCay: React.FC<{size?: number; color?: string}> = ({size = 34, color = '#6DBE6A'}) =>
  <svg width={size} height={size} viewBox="0 0 40 40" style={{display: 'inline-block', verticalAlign: 'middle'}}>
    <path d="M6,34 C6,14 18,4 36,4 C36,22 26,34 6,34Z" fill={color} /><path d="M6,34 C14,24 22,16 30,10" stroke="#2F6B3A" strokeWidth={2.5} fill="none" />
  </svg>;

export const Watermark: React.FC = () =>
  <div style={{position: 'absolute', right: 36, top: 92, fontFamily: FONT.tieuDe, fontWeight: 700, fontSize: 34, color: '#fff', opacity: 0.85, display: 'flex', gap: 8, alignItems: 'center', ...outline('rgba(30,20,10,.55)', 6)}}>
    <LaCay size={34} />Hiên Rừng Nhỏ</div>;

export const Vignette: React.FC<{op?: number}> = ({op = 0.45}) =>
  <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(10,5,20,${op}) 100%)`, pointerEvents: 'none'}} />;

/** Hạt nhiễu giấy nhẹ cho cảm giác vẽ tay/hoài niệm. */
export const Paper: React.FC<{op?: number}> = ({op = 0.07}) => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{opacity: op, mixBlendMode: 'multiply', pointerEvents: 'none',
    backgroundImage: `repeating-radial-gradient(circle at ${(f * 37) % 100}% ${(f * 53) % 100}%, #000 0, #000 1px, transparent 1px, transparent 4px)`}} />;
};
