// Nhân vật có khớp (rối 2D): Đô, Xu, má, ba, ngoại. Vẽ bằng SVG, mỗi khớp xoay được.
// Góc: 0 = tay/chân buông thẳng xuống; số âm = đưa ra phía trước (nhân vật quay mặt sang phải).
import React from 'react';
import {useCurrentFrame} from 'remotion';

export type Who = 'do' | 'xu' | 'ma' | 'ba' | 'ngoai';
export type Eyes = 'open' | 'closed' | 'happy' | 'wide';
export type Mouth = 'smile' | 'open' | 'o' | 'grin' | 'flat' | 'talk';
export type Hold = 'quatmo' | 'chai' | 'dieu' | 'phone' | 'bi' | 'sach' | null;
export type Act = 'idle' | 'talk' | 'wave' | 'cheer' | 'walk' | 'run' | 'sneak' | 'fan' | 'sit' | 'sitfan' | 'sleep' | 'scared'
  | 'point' | 'jump' | 'laugh' | 'lookup' | 'hug' | 'carry' | 'hold' | 'scold' | 'sittalk' | 'kite';

type Pose = {hipL: number; kneeL: number; hipR: number; kneeR: number; shL: number; elL: number; shR: number; elR: number;
  tilt: number; head: number; dy: number; dx: number; eyes: Eyes; mouth: Mouth; lie?: boolean; sit?: boolean; floor?: boolean};

const SKIN = '#F7D3B5', SKIN2 = '#E9B894', HAIR = '#2B211C';
type Look = {kid: boolean; top: string; top2?: string; bottom: string; shoe: string; sock?: string; dress?: boolean; longTop?: boolean; hair: string};
const LOOK: Record<Who, Look> = {
  do: {kid: true, top: '#9DA3A9', bottom: '#3D4250', shoe: '#8B7F70', sock: '#FFFFFF', hair: HAIR},
  xu: {kid: true, top: '#2F5DA8', top2: '#E9488C', bottom: '#2F5DA8', shoe: '#A0623C', sock: '#FFFFFF', dress: true, hair: HAIR},
  ma: {kid: false, top: '#D99AC0', bottom: '#26252B', shoe: '#8A5A34', longTop: true, hair: HAIR},
  ba: {kid: false, top: '#4B5A78', bottom: '#26262B', shoe: '#3A3A40', hair: HAIR},
  ngoai: {kid: false, top: '#8E6E5A', bottom: '#2A2530', shoe: '#5A3A22', longTop: true, hair: '#B9B4AE'},
};

const D = (kid: boolean) => kid
  ? {legU: 62, legL: 60, legW: 30, torso: 108, torW: 112, armU: 52, armL: 48, armW: 24, headRx: 92, headRy: 86, neck: 10}
  : {legU: 112, legL: 108, legW: 38, torso: 190, torW: 120, armU: 92, armL: 84, armW: 28, headRx: 62, headRy: 66, neck: 22};

// ---------------- động tác ----------------
const S = Math.sin, C = Math.cos;
const base = (t: number): Pose => ({hipL: 0, kneeL: 0, hipR: 0, kneeR: 0, shL: 8, elL: -6, shR: -8, elR: -6, tilt: 0, head: S(t / 37) * 3,
  dy: S(t / 11) * 2, dx: 0, eyes: 'open', mouth: 'smile'});

export const pose = (act: Act, t: number, speed = 1): Pose => {
  const p = base(t); const k = t * speed;
  switch (act) {
    case 'talk': return {...p, mouth: 'talk', shR: -20 + S(k / 7) * 10, elR: -40};
    case 'wave': return {...p, shR: -140, elR: -20 + S(k / 4) * 28, mouth: 'open', eyes: 'happy'};
    case 'cheer': { const j = Math.max(0, S(k / 6)); return {...p, shL: 155 + S(k / 4) * 10, shR: -155 - S(k / 4) * 10, elL: 10, elR: -10, dy: -j * 40, kneeL: j * 30, kneeR: j * 30, hipL: -j * 15, hipR: -j * 15, eyes: 'happy', mouth: 'open'}; }
    case 'jump': { const j = Math.max(0, S(k / 7)); return {...p, shL: 60 + j * 90, shR: -60 - j * 90, dy: -j * 70, hipL: -j * 30, kneeL: j * 60, hipR: -j * 10, kneeR: j * 30, eyes: 'happy', mouth: 'open'}; }
    case 'walk': { const a = S(k / 5); return {...p, hipL: a * 24, hipR: -a * 24, kneeL: Math.max(0, -C(k / 5)) * 30, kneeR: Math.max(0, C(k / 5)) * 30,
      shL: -a * 24, shR: a * 24, elL: -15, elR: -15, dy: -Math.abs(S(k / 5)) * 8, tilt: 3}; }
    case 'run': { const a = S(k / 3.2); return {...p, hipL: a * 42, hipR: -a * 42, kneeL: 20 + Math.max(0, -C(k / 3.2)) * 60, kneeR: 20 + Math.max(0, C(k / 3.2)) * 60,
      shL: -a * 50, shR: a * 50, elL: -80, elR: -80, dy: -Math.abs(S(k / 3.2)) * 22, tilt: 10, mouth: 'open', eyes: 'happy'}; }
    case 'kite': { const a = S(k / 3.6); return {...p, hipL: a * 36, hipR: -a * 36, kneeL: 15 + Math.max(0, -C(k / 3.6)) * 50, kneeR: 15 + Math.max(0, C(k / 3.6)) * 50,
      shL: -a * 40, elL: -70, shR: -150 + S(k / 9) * 8, elR: -10, dy: -Math.abs(S(k / 3.6)) * 18, tilt: 6, mouth: 'open', eyes: 'happy'}; }
    case 'sneak': { const a = S(k / 9); return {...p, hipL: a * 26, hipR: -a * 26, kneeL: 25 + Math.max(0, -C(k / 9)) * 30, kneeR: 25 + Math.max(0, C(k / 9)) * 30,
      shL: -70 + a * 10, elL: -90, shR: -80 - a * 10, elR: -95, tilt: 14, dy: 8 - Math.abs(a) * 8, mouth: 'o', head: 6}; }
    case 'fan': return {...p, shR: -60 + S(k / 4) * 35, elR: -50 + S(k / 4 + 1) * 25, mouth: 'talk'};
    case 'sit': return {...p, sit: true, floor: true, hipL: -84, kneeL: 30, hipR: -78, kneeR: 50, shL: -10, elL: -40, shR: -20, elR: -40};
    case 'sitfan': return {...p, sit: true, floor: true, hipL: -84, kneeL: 30, hipR: -78, kneeR: 50, shL: -10, elL: -40, shR: -75 + S(k / 4) * 35, elR: -45 + S(k / 4 + 1) * 25, mouth: 'talk'};
    case 'sittalk': return {...p, sit: true, floor: true, hipL: -84, kneeL: 30, hipR: -78, kneeR: 50, shL: -20 + S(k / 9) * 15, elL: -50, shR: -30 - S(k / 7) * 20, elR: -60, mouth: 'talk'};
    case 'sleep': return {...p, lie: true, shL: 4, shR: -4, elL: 0, elR: 0, eyes: 'closed', mouth: 'o', dy: S(k / 18) * 3, head: S(k / 40) * 2};
    case 'scared': return {...p, shL: -150, elL: -60, shR: -150, elR: -60, dx: S(k * 2.4) * 4, eyes: 'wide', mouth: 'o', kneeL: 10, kneeR: 10, dy: 4};
    case 'point': return {...p, shR: -115 + S(k / 15) * 5, elR: -5, eyes: 'wide', mouth: 'open', head: -6};
    case 'lookup': return {...p, head: -14, shR: -120, elR: -10, eyes: 'wide', mouth: 'o'};
    case 'laugh': return {...p, dy: -Math.abs(S(k / 4)) * 10, shL: 30, elL: -100, shR: -30, elR: -100, eyes: 'happy', mouth: 'open', tilt: S(k / 4) * 4};
    case 'hug': return {...p, shL: -70, elL: -70, shR: -70, elR: -70, eyes: 'happy', mouth: 'smile', tilt: 6};
    case 'hold': return {...p, shR: -50, elR: -60};
    case 'scold': return {...p, shL: 30, elL: -110, shR: -130 + S(k / 3) * 15, elR: -40, mouth: 'talk', eyes: 'open', tilt: -4};
    default: return p;
  }
};

// ---------------- vẽ ----------------
const Limb: React.FC<{x: number; y: number; a1: number; a2: number; l1: number; l2: number; w: number; c1: string; c2: string; split?: number; end?: React.ReactNode}> =
  ({x, y, a1, a2, l1, l2, w, c1, c2, split, end}) =>
    <g transform={`translate(${x},${y}) rotate(${a1})`}>
      <rect x={-w / 2} y={-w / 2} width={w} height={l1 + w} rx={w / 2} fill={c2} />
      {split !== undefined && <rect x={-w / 2 - 2} y={-w / 2} width={w + 4} height={split + w / 2} rx={w / 3} fill={c1} />}
      <g transform={`translate(0,${l1}) rotate(${a2})`}>
        <rect x={-w / 2 + 1} y={-w / 2} width={w - 2} height={l2 + w / 2} rx={(w - 2) / 2} fill={c2} />
        <g transform={`translate(0,${l2})`}>{end}</g>
      </g>
    </g>;

const Item: React.FC<{hold: Hold}> = ({hold}) => {
  if (hold === 'quatmo') return <g transform="rotate(-90) translate(0,-6)"><rect x={-5} y={-10} width={10} height={60} rx={4} fill="#8A6235" transform="rotate(180)" />
    <path d="M-60,-60 C-66,-140 66,-140 60,-60 Q0,-44 -60,-60Z" fill="#D8B77A" stroke="#B48E52" strokeWidth={4} /></g>;
  if (hold === 'chai') return <g transform="translate(0,10)"><rect x={-22} y={0} width={44} height={62} rx={14} fill="#CFE8E4" opacity={0.75} stroke="#fff" strokeWidth={3} />
    <rect x={-11} y={-12} width={22} height={14} rx={4} fill="#B88A55" /><circle cx={-6} cy={28} r={6} fill="#F6FF9E" /><circle cx={8} cy={44} r={5} fill="#F6FF9E" /><circle cx={4} cy={18} r={4} fill="#F6FF9E" /></g>;
  if (hold === 'dieu') return <g><circle r={14} fill="#C9A27A" stroke="#8A6235" strokeWidth={4} /></g>;
  if (hold === 'phone') return <g transform="rotate(-20)"><rect x={-13} y={-4} width={26} height={44} rx={5} fill="#2C3A56" /><rect x={-10} y={0} width={20} height={34} rx={3} fill="#BFE6FF" /></g>;
  if (hold === 'bi') return <circle cx={0} cy={14} r={10} fill="#3E7BB8" stroke="#fff" strokeWidth={3} />;
  if (hold === 'sach') return <g transform="translate(0,6)"><rect x={-30} y={0} width={60} height={42} rx={4} fill="#E8574A" /><rect x={-26} y={4} width={52} height={34} fill="#FFF6E5" /><line x1={0} y1={4} x2={0} y2={38} stroke="#C9A27A" strokeWidth={3} /></g>;
  return null;
};

const Face: React.FC<{who: Who; eyes: Eyes; mouth: Mouth; t: number; rx: number; ry: number}> = ({who, eyes, mouth, t, rx, ry}) => {
  const blink = eyes === 'open' && (t % 97) < 4;
  const ex = rx * 0.36, ey = ry * 0.08, er = rx * 0.11;
  const kid = who === 'do' || who === 'xu';
  const eye = (sx: number) => {
    const x = sx * ex;
    if (eyes === 'closed' || blink) return <path d={`M${x - er},${ey} Q${x},${ey + er * 0.9} ${x + er},${ey}`} stroke="#2B211C" strokeWidth={er * 0.45} fill="none" strokeLinecap="round" />;
    if (eyes === 'happy') return <path d={`M${x - er},${ey + er * 0.4} Q${x},${ey - er * 1.1} ${x + er},${ey + er * 0.4}`} stroke="#2B211C" strokeWidth={er * 0.45} fill="none" strokeLinecap="round" />;
    const k = eyes === 'wide' ? 1.25 : 1;
    return <g><ellipse cx={x} cy={ey} rx={er * 0.85 * k} ry={er * 1.15 * k} fill="#2B211C" /><circle cx={x + er * 0.3} cy={ey - er * 0.45} r={er * 0.35} fill="#fff" /></g>;
  };
  const my = ry * 0.42, mw = rx * 0.2;
  let m: Mouth = mouth;
  if (mouth === 'talk') m = Math.floor(t / 4) % 3 === 0 ? 'smile' : Math.floor(t / 4) % 3 === 1 ? 'open' : 'o';
  const mouthEl = m === 'smile' ? <path d={`M${-mw},${my} Q0,${my + mw * 0.9} ${mw},${my}`} stroke="#8A3B2A" strokeWidth={rx * 0.05} fill="none" strokeLinecap="round" />
    : m === 'open' ? <path d={`M${-mw * 1.1},${my - 2} Q0,${my + mw * 1.6} ${mw * 1.1},${my - 2}Z`} fill="#A8392E" />
    : m === 'o' ? <ellipse cx={0} cy={my + 4} rx={mw * 0.45} ry={mw * 0.55} fill="#A8392E" />
    : m === 'grin' ? <path d={`M${-mw * 1.2},${my - 4} Q0,${my + mw * 1.4} ${mw * 1.2},${my - 4}Z`} fill="#fff" stroke="#8A3B2A" strokeWidth={3} />
    : <line x1={-mw * 0.7} y1={my + 4} x2={mw * 0.7} y2={my + 4} stroke="#8A3B2A" strokeWidth={rx * 0.05} strokeLinecap="round" />;
  return <g>
    {eye(-1)}{eye(1)}
    {kid && <><ellipse cx={-ex - er * 0.6} cy={ey + er * 2} rx={er * 1.3} ry={er * 0.8} fill="#F4A3A0" opacity={0.6} /><ellipse cx={ex + er * 0.6} cy={ey + er * 2} rx={er * 1.3} ry={er * 0.8} fill="#F4A3A0" opacity={0.6} /></>}
    <path d={`M${-ex - er},${ey - er * 2.2} q${er},${-er * 0.6} ${er * 2},0 M${ex - er},${ey - er * 2.2} q${er},${-er * 0.6} ${er * 2},0`} stroke="#2B211C" strokeWidth={er * 0.35} fill="none" strokeLinecap="round" opacity={0.85} />
    {mouthEl}
  </g>;
};

const Head: React.FC<{who: Who; rx: number; ry: number; eyes: Eyes; mouth: Mouth; t: number; lie?: boolean}> = ({who, rx, ry, eyes, mouth, t, lie}) => {
  const L = LOOK[who];
  return <g>
    {/* tóc sau */}
    {who === 'xu' && <path d={`M${-rx * 1.08},${-ry * 0.2} C${-rx * 1.15},${ry * 0.9} ${-rx * 0.6},${ry * 1.0} ${-rx * 0.4},${ry * 0.8} L${rx * 0.4},${ry * 0.8} C${rx * 0.6},${ry * 1.0} ${rx * 1.15},${ry * 0.9} ${rx * 1.08},${-ry * 0.2}Z`} fill={L.hair} />}
    {(who === 'ma' || who === 'ngoai') && <circle cx={-rx * 0.95} cy={-ry * 0.35} r={rx * 0.42} fill={L.hair} />}
    <circle cx={-rx * 0.98} cy={ry * 0.12} r={rx * 0.17} fill={SKIN2} /><circle cx={rx * 0.98} cy={ry * 0.12} r={rx * 0.17} fill={SKIN2} />
    <ellipse cx={0} cy={0} rx={rx} ry={ry} fill={SKIN} />
    {/* tóc trước */}
    {who === 'do' && <path d={`M${-rx * 0.98},${-ry * 0.05} C${-rx},${-ry * 0.9} ${rx},${-ry * 0.9} ${rx * 0.98},${-ry * 0.05} L${rx * 0.75},${-ry * 0.3} L${rx * 0.5},${-ry * 0.42} L${-rx * 0.5},${-ry * 0.42} L${-rx * 0.8},${-ry * 0.25}Z`} fill={L.hair} />}
    {who === 'xu' && <path d={`M${-rx * 1.02},${ry * 0.1} C${-rx * 1.05},${-ry * 1.05} ${rx * 1.05},${-ry * 1.05} ${rx * 1.02},${ry * 0.1} L${rx * 0.85},${-ry * 0.25} Q${rx * 0.5},${-ry * 0.32} ${rx * 0.3},${-ry * 0.42} Q0,${-ry * 0.3} ${-rx * 0.3},${-ry * 0.45} Q${-rx * 0.6},${-ry * 0.32} ${-rx * 0.85},${-ry * 0.25}Z`} fill={L.hair} />}
    {(who === 'ma' || who === 'ba' || who === 'ngoai') && <path d={`M${-rx},${ry * 0.05} C${-rx * 1.05},${-ry * 1.1} ${rx * 1.05},${-ry * 1.1} ${rx},${ry * 0.05} C${rx * 0.7},${-ry * 0.5} ${-rx * 0.4},${-ry * 0.55} ${-rx},${ry * 0.05}Z`} fill={L.hair} />}
    <Face who={who} eyes={eyes} mouth={mouth} t={t} rx={rx} ry={ry} />
    {/* nón */}
    {who === 'do' && !lie && <g>
      <path d={`M${-rx * 0.95},${-ry * 0.3} C${-rx * 0.95},${-ry * 1.25} ${rx * 0.95},${-ry * 1.25} ${rx * 0.95},${-ry * 0.3}Z`} fill="#E0453C" />
      <path d={`M${-rx * 0.95},${-ry * 0.3} Q0,${-ry * 0.42} ${rx * 0.95},${-ry * 0.3} L${rx * 0.95},${-ry * 0.2} Q0,${-ry * 0.3} ${-rx * 0.95},${-ry * 0.2}Z`} fill="#B9302A" />
      <path d={`M${-rx * 0.8},${-ry * 0.35} Q${-rx * 1.6},${-ry * 0.45} ${-rx * 1.55},${-ry * 0.1} Q${-rx * 1.2},${-ry * 0.05} ${-rx * 0.75},${-ry * 0.15}Z`} fill="#2E3550" />
      <circle cx={0} cy={-ry * 1.0} r={rx * 0.07} fill="#B9302A" />
    </g>}
    {who === 'xu' && !lie && <g>
      <ellipse cx={0} cy={-ry * 0.55} rx={rx * 1.55} ry={ry * 0.3} fill="#E6C98E" stroke="#C9A66A" strokeWidth={4} />
      <path d={`M${-rx * 0.8},${-ry * 0.55} C${-rx * 0.85},${-ry * 1.35} ${rx * 0.85},${-ry * 1.35} ${rx * 0.8},${-ry * 0.55}Z`} fill="#EBD29C" stroke="#C9A66A" strokeWidth={4} />
      <path d={`M${-rx * 0.8},${-ry * 0.62} Q0,${-ry * 0.5} ${rx * 0.8},${-ry * 0.62} L${rx * 0.82},${-ry * 0.8} Q0,${-ry * 0.68} ${-rx * 0.82},${-ry * 0.8}Z`} fill="#E58A9A" />
    </g>}
    {who === 'ngoai' && <path d={`M${-rx * 1.05},${-ry * 0.4} Q0,${-ry * 1.25} ${rx * 1.05},${-ry * 0.4} Q0,${-ry * 0.75} ${-rx * 1.05},${-ry * 0.4}Z`} fill="#3A2E2A" opacity={0.85} />}
  </g>;
};

/** Thân áo/váy. */
const Body: React.FC<{who: Who; w: number; h: number}> = ({who, w, h}) => {
  const L = LOOK[who];
  if (L.dress) return <g>
    <defs><pattern id="hoa" width="34" height="34" patternUnits="userSpaceOnUse"><rect width="34" height="34" fill={L.top} />
      <circle cx="8" cy="8" r="5" fill="#E9488C" /><circle cx="25" cy="20" r="4.5" fill="#FFFFFF" /><circle cx="12" cy="27" r="3.5" fill="#5BC0C8" /><circle cx="27" cy="5" r="3" fill="#F7B6D2" /></pattern></defs>
    <path d={`M${-w * 0.42},${-h} L${w * 0.42},${-h} L${w * 0.85},${h * 0.25} Q0,${h * 0.38} ${-w * 0.85},${h * 0.25}Z`} fill="url(#hoa)" stroke="#23478A" strokeWidth={3} />
  </g>;
  if (L.longTop) return <g>
    <path d={`M${-w / 2},${-h} L${w / 2},${-h} L${w * 0.58},${h * 0.25} L${-w * 0.58},${h * 0.25}Z`} fill={L.top} />
    <line x1={0} y1={-h + 8} x2={0} y2={h * 0.2} stroke="rgba(0,0,0,.12)" strokeWidth={4} />
    {[0.25, 0.45, 0.65].map(k => <circle key={k} cx={w * 0.12} cy={-h + h * k} r={4} fill="rgba(255,255,255,.7)" />)}
  </g>;
  return <g>
    <rect x={-w / 2} y={-h} width={w} height={h + 8} rx={w * 0.22} fill={L.top} />
    {who === 'do' && <><rect x={w * 0.08} y={-h * 0.72} width={w * 0.26} height={h * 0.24} rx={4} fill="#868C92" /><rect x={-w / 2} y={-2} width={w} height={24} rx={8} fill={L.bottom} /></>}
    {who === 'ba' && <g>{/* khăn vắt cổ */}<path d={`M${-w * 0.46},${-h + 6} Q0,${-h + 38} ${w * 0.46},${-h + 6} L${w * 0.4},${-h - 8} Q0,${-h + 18} ${-w * 0.4},${-h - 8}Z`} fill="#F1E8D2" stroke="#D8CBAE" strokeWidth={3} /><rect x={-w * 0.4} y={-h + 4} width={w * 0.16} height={h * 0.42} rx={6} fill="#F1E8D2" stroke="#D8CBAE" strokeWidth={3} /></g>}
  </g>;
};

export type RigProps = {who: Who; x: number; y: number; s?: number; flip?: boolean; act?: Act; t0?: number; speed?: number;
  eyes?: Eyes; mouth?: Mouth; hold?: Hold; holdL?: Hold; tint?: number; rot?: number; op?: number};

/** Một nhân vật có khớp. (x, y) = chỗ chân chạm đất. */
export const Rig: React.FC<RigProps> = ({who, x, y, s = 1, flip, act = 'idle', t0 = 0, speed = 1, eyes, mouth, hold = null, holdL = null, tint = 0, rot = 0, op = 1}) => {
  const f = useCurrentFrame(); const t = f - t0;
  const L = LOOK[who]; const d = D(L.kid);
  const p = pose(act, t, speed);
  const legLen = d.legU + d.legL + 14;
  const hipY = -legLen;
  const shY = hipY - d.torso;
  const headY = shY - d.neck - d.headRy * 0.88;
  const hipX = d.torW * 0.22;
  const shX = d.torW * 0.42;
  const foot = (c: string) => <g>{L.sock && <rect x={-d.legW / 2} y={-14} width={d.legW} height={14} fill={L.sock} />}
    <ellipse cx={d.legW * 0.35} cy={4} rx={d.legW * 0.95} ry={d.legW * 0.45} fill={c} /><rect x={-d.legW * 0.6} y={4} width={d.legW * 1.9} height={6} rx={3} fill="#F2EDE6" /></g>;
  const hand = (h: Hold) => <g><circle r={d.armW * 0.62} fill={SKIN} /><Item hold={h} /></g>;
  const sleeve = L.dress ? '#2F5DA8' : L.top;
  const legC1 = L.dress ? SKIN : L.bottom;
  const shortsSplit = who === 'do' ? d.legU * 0.7 : who === 'ba' ? d.legU * 0.85 : who === 'ma' ? d.legU + d.legL * 0.75 : undefined;
  const lyingT = p.lie ? `translate(${0},${-d.torW * 0.42}) rotate(-90)` : '';
  const sitDy = p.sit ? (p.floor ? legLen - d.legW * 0.6 : d.legU * 0.95) : 0;
  const filt = tint ? `brightness(${1 - tint * 0.5}) saturate(${1 - tint * 0.3})` : undefined;
  const legs = (side: 'L' | 'R') => {
    const a1 = side === 'L' ? p.hipL : p.hipR, a2 = side === 'L' ? p.kneeL : p.kneeR;
    return <Limb x={(side === 'L' ? -1 : 1) * hipX * (p.sit ? 0.4 : 1)} y={hipY} a1={a1} a2={a2} l1={d.legU} l2={d.legL} w={d.legW}
      c1={who === 'do' || who === 'ba' || who === 'ma' ? L.bottom : legC1} c2={who === 'do' || who === 'ba' || who === 'ma' ? SKIN : (L.kid ? SKIN : L.bottom)} split={shortsSplit} end={foot(L.shoe)} />;
  };
  const arm = (side: 'L' | 'R') => {
    const a1 = side === 'L' ? p.shL : p.shR, a2 = side === 'L' ? p.elL : p.elR;
    return <Limb x={(side === 'L' ? -1 : 1) * shX} y={shY + d.armW * 0.5} a1={a1} a2={a2} l1={d.armU} l2={d.armL} w={d.armW}
      c1={sleeve} c2={SKIN} split={L.kid ? d.armU * 0.55 : d.armU * 0.95} end={hand(side === 'R' ? hold : holdL)} />;
  };
  return <g transform={`translate(${x},${y}) scale(${flip ? -s : s},${s}) rotate(${rot})`} opacity={op} style={{filter: filt}}>
    {!p.lie && <ellipse cx={0} cy={4} rx={d.torW * 0.6 * (1 + p.dy / 200)} ry={10} fill="rgba(0,0,0,.18)" />}
    <g transform={lyingT}>
      <g transform={`translate(${p.dx},${p.dy + sitDy})`}>
        <g transform={`rotate(${p.tilt} 0 ${hipY})`}>
          {arm('L')}
          {legs('L')}
          {L.dress && legs('R')}
          <g transform={`translate(0,${hipY})`}><Body who={who} w={d.torW} h={d.torso} /></g>
          {!L.dress && legs('R')}
          <rect x={-d.armW * 0.4} y={shY - d.neck - 4} width={d.armW * 0.8} height={d.neck + 10} fill={SKIN2} />
          <g transform={`translate(0,${headY}) rotate(${p.head})`}><Head who={who} rx={d.headRx} ry={d.headRy} eyes={eyes ?? p.eyes} mouth={mouth ?? p.mouth} t={t} lie={p.lie} /></g>
          {arm('R')}
        </g>
      </g>
    </g>
  </g>;
};

/** Bọc Rig trong một svg toàn khung 1080×1920. */
export const Nv: React.FC<RigProps> = props =>
  <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}><Rig {...props} /></svg>;
