// Tập 2 · Trưa hè trốn ngủ — 14 cảnh.
import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig, spring} from 'remotion';
import {W, H, ip, EO, EIO, Camera, Svg, Sky, Stars, Moon, Sun, Cloud, Fireflies, Glow, Hills, Grass, Palm, NhaQue, QuatMo, Char, Bong,
  Pop, Bubble, FONT, MAU, rnd} from '../kit';
import {SceneProps} from '../types';
import {wf, Sfx, TitleCard, YearBadge, Tint, TrichVo, KetChung} from './chung';

// ---------- đồ vật ----------
export const QuatMay: React.FC<{x: number; y: number; s?: number}> = ({x, y, s = 1}) => {
  const f = useCurrentFrame(); const a = f * 38; const sw = Math.sin(f / 40) * 25;
  return <Svg><g transform={`translate(${x},${y}) scale(${s})`}>
    <ellipse cx={0} cy={0} rx={90} ry={22} fill="#5B8FA8" /><rect x={-10} y={-330} width={20} height={330} fill="#7FA9BC" />
    <g transform={`translate(0,-360) scale(${Math.cos(sw * Math.PI / 180)},1)`}>
      <circle r={120} fill="#E9F4F7" opacity={0.5} stroke="#7FA9BC" strokeWidth={6} />
      <g transform={`rotate(${a})`}>{[0, 120, 240].map(r => <ellipse key={r} cx={0} cy={-55} rx={34} ry={58} fill="#E8574A" opacity={0.85} transform={`rotate(${r})`} />)}</g>
      <circle r={22} fill="#C9463B" />
      {[0, 30, 60, 90, 120, 150].map(r => <line key={r} x1={-120} y1={0} x2={120} y2={0} stroke="#7FA9BC" strokeWidth={2} transform={`rotate(${r})`} />)}
    </g></g></Svg>;
};

export const DongHo: React.FC<{x: number; y: number; s?: number; gio?: string}> = ({x, y, s = 1, gio}) => {
  const f = useCurrentFrame();
  return <Svg><g transform={`translate(${x},${y}) scale(${s})`}>
    <circle r={110} fill="#FFFDF4" stroke="#8A5A3C" strokeWidth={16} />
    {Array.from({length: 12}).map((_, i) => <rect key={i} x={-4} y={-95} width={8} height={18} fill="#8A5A3C" transform={`rotate(${i * 30})`} />)}
    <rect x={-5} y={-80} width={10} height={80} rx={5} fill="#3A2A1E" transform={`rotate(${f * 6})`} />
    <rect x={-6} y={-55} width={12} height={55} rx={6} fill="#3A2A1E" transform={`rotate(${f * 0.5})`} />
    <circle r={10} fill={MAU.do} />
    {gio && <text y={60} textAnchor="middle" fontFamily={FONT.tieuDe} fontWeight={800} fontSize={34} fill={MAU.do}>{gio}</text>}
  </g></Svg>;
};

export const Chieu: React.FC<{y?: number}> = ({y = 1430}) => <Svg>
  <path d={`M140,${y} L940,${y} L1010,${y + 330} L70,${y + 330}Z`} fill="#E5C27A" />
  {Array.from({length: 12}).map((_, i) => <path key={i} d={`M${140 + i * 0} ,${y + i * 27.5} L${940},${y + i * 27.5}`} stroke={i % 3 ? '#D4A95C' : MAU.do} strokeWidth={i % 3 ? 3 : 7} opacity={0.8}
    transform={`translate(${-i * 5.8},0) scale(${1 + i * 0.0125},1)`} />)}
</Svg>;

export const NhaTrua: React.FC<{dim?: number}> = ({dim = 0}) => <>
  <Sky c={['#F7D9A8', '#EFC08A']} />
  <Svg>
    <rect x={620} y={480} width={360} height={420} fill="#9ED8F0" />
    <circle cx={900} cy={560} r={50} fill="#FFE27A" />
    <path d="M620,820 Q760,760 980,800 L980,900 L620,900Z" fill="#8CC57A" />
    {[0, 1, 2, 3, 4].map(i => <rect key={i} x={645 + i * 76} y={480} width={10} height={420} fill="#4F6E4A" />)}
    <rect x={610} y={470} width={380} height={440} fill="none" stroke="#7A4A2E" strokeWidth={20} />
    <path d="M620,900 L420,1430 L780,1430 L980,900Z" fill="#FFF3C4" opacity={0.28} />
  </Svg>
  <Svg><defs><pattern id="gach2" width="120" height="120" patternUnits="userSpaceOnUse">
    <rect width="120" height="120" fill="#E8D3B0" /><circle cx="60" cy="60" r="34" fill="none" stroke="#C47B5A" strokeWidth="10" /><circle cx="60" cy="60" r="10" fill="#4E8C8A" />
    <path d="M0,0 L30,0 L0,30Z M120,0 L90,0 L120,30Z M0,120 L30,120 L0,90Z M120,120 L90,120 L120,90Z" fill="#4E8C8A" /></pattern></defs>
    <rect x={0} y={1300} width={W} height={H - 1300} fill="url(#gach2)" /><rect x={0} y={1280} width={W} height={26} fill="#B57D52" /></Svg>
  <Palm x={1040} y={900} s={0.5} flip />
  <Tint color="#1B1030" op={dim} />
</>;

export const Chuonchuon: React.FC<{n?: number; seed?: string}> = ({n = 6, seed = 'cc'}) => {
  const f = useCurrentFrame();
  return <Svg>{Array.from({length: n}).map((_, i) => {
    const x = 100 + rnd(seed + i) * 880 + Math.sin(f / (20 + i * 3) + i) * 140, y = 500 + rnd(seed + 'y' + i) * 700 + Math.cos(f / (17 + i * 2) + i) * 70;
    const fl = Math.sin(f * 2.4 + i) * 0.6;
    return <g key={i} transform={`translate(${x},${y}) rotate(${Math.sin(f / 15 + i) * 25})`}>
      <ellipse cx={-26} cy={-8} rx={30} ry={9 * (1 + fl)} fill="#DFF4FF" opacity={0.8} /><ellipse cx={26} cy={-8} rx={30} ry={9 * (1 - fl)} fill="#DFF4FF" opacity={0.8} />
      <rect x={-4} y={-14} width={8} height={56} rx={4} fill={i % 2 ? '#E8574A' : '#3E7BB8'} /><circle cx={0} cy={-16} r={8} fill="#2A2447" />
    </g>; })}</Svg>;
};

export const Dieu: React.FC<{x: number; y: number; hx: number; hy: number}> = ({x, y, hx, hy}) => {
  const f = useCurrentFrame(); const dx = Math.sin(f / 25) * 40, dy = Math.cos(f / 31) * 30;
  return <Svg>
    <path d={`M${hx},${hy} Q${(hx + x) / 2 + 60},${(hy + y) / 2 + 80} ${x + dx},${y + dy + 60}`} stroke="#fff" strokeWidth={3} fill="none" />
    <g transform={`translate(${x + dx},${y + dy}) rotate(${Math.sin(f / 18) * 10})`}>
      <path d="M0,-70 L52,0 L0,80 L-52,0Z" fill={MAU.do} /><path d="M0,-70 L0,80 M-52,0 L52,0" stroke="#FFE9C7" strokeWidth={4} />
      <path d={`M0,80 Q${-30 + Math.sin(f / 6) * 20},140 ${10},190 Q${40 + Math.sin(f / 7) * 20},240 0,300`} stroke={MAU.vang} strokeWidth={7} fill="none" />
    </g></Svg>;
};

export const NgoaiDongNen: React.FC<{parallax?: number}> = ({parallax = 0.4}) => <>
  <Sky c={['#7EC8F0', '#BDE6F7', '#FFF1D0']} stops={[0, 55, 100]} />
  <Sun x={880} y={330} r={80} />
  <Cloud x={50} y={420} s={1} speed={0.6} /><Cloud x={600} y={300} s={0.75} speed={0.4} /><Cloud x={900} y={560} s={0.6} speed={0.7} />
  <Hills y={1050} color="#A6D58A" amp={80} seed={1} parallax={parallax * 0.4} />
  <Hills y={1200} color="#86C06A" amp={60} seed={5} parallax={parallax * 0.8} />
  <Svg><rect x={0} y={1280} width={W} height={700} fill="#74B35A" />
    {Array.from({length: 14}).map((_, i) => <path key={i} d={`M${i * 90 - 120},1920 Q${i * 90 + 20},1500 ${i * 82 + 40},1280`} stroke="#66A44E" strokeWidth={8} fill="none" />)}</Svg>
  <Palm x={90} y={1300} s={1} /><Palm x={1010} y={1260} s={0.8} flip />
</>;

export const Mung: React.FC<{op?: number}> = ({op = 1}) => {
  const f = useCurrentFrame(); const sw = Math.sin(f / 30) * 6;
  return <Svg><g opacity={op}>
    <path d={`M200,${700 + sw} L880,${700 - sw} L1000,1600 L80,1600Z`} fill="#EAF2FF" opacity={0.22} stroke="#EAF2FF" strokeOpacity={0.6} strokeWidth={4} />
    {Array.from({length: 22}).map((_, i) => <line key={i} x1={200 + i * 32} y1={700} x2={80 + i * 42} y2={1600} stroke="#EAF2FF" strokeOpacity={0.18} strokeWidth={2} />)}
    {Array.from({length: 20}).map((_, i) => <line key={'h' + i} x1={200 - i * 6} y1={700 + i * 45} x2={880 + i * 6} y2={700 + i * 45} stroke="#EAF2FF" strokeOpacity={0.14} strokeWidth={2} />)}
  </g></Svg>;
};

// ---------- 1. Kẻ thù số 1 (hook) ----------
export const KeThu: React.FC<SceneProps> = ({dur, lines, tl}) => {
  const f = useCurrentFrame();
  const giac = wf(lines, 1, 'giấc');
  return <AbsoluteFill>
    <Camera dur={dur} z={[1.25, 1.05]} y={[-60, 0]}>
      <NhaTrua />
      <DongHo x={300} y={720} s={1.15} gio="12:00" />
      <QuatMay x={880} y={1500} s={0.9} />
      <Chieu />
      <Char src="xu_ngacnhien" x={420} y={1640} h={520} anim="shake" from="pop" delay={0} />
      <Char src="do_suynghi" x={660} y={1660} h={540} anim="bob" from="pop" delay={4} flip />
    </Camera>
    <Pop text="KẺ THÙ SỐ 1!" x={540} y={1060} delay={giac} size={120} color="#FF6B5A" rot={-10} dur={200} />
    <YearBadge text="1998" x={170} y={980} delay={8} />
  </AbsoluteFill>;
};

// ---------- 2. Má ru ----------
export const MaRu: React.FC<SceneProps> = ({dur, tl}) =>
  <AbsoluteFill>
    <Camera dur={dur} z={[1.0, 1.1]} x={[0, -30]}>
      <NhaTrua />
      <DongHo x={300} y={720} s={0.9} />
      <QuatMay x={900} y={1500} s={0.85} />
      <Chieu />
      <Bong x={250} y={1600} s={1.05} kieu="ma" ngoi color="#7A5A6E" />
      <QuatMo x={380} y={1270} s={0.9} />
      <Char src="xu_cuoi2" x={560} y={1660} h={470} anim="bob" from="bottom" delay={4} />
      <Char src="do_cuoi" x={770} y={1670} h={490} anim="bob" from="bottom" delay={10} flip />
    </Camera>
    <TitleCard so={tl.so} ten={tl.ten} delay={6} out={dur - 16} />
  </AbsoluteFill>;

// ---------- 3. Ca dao: cầu tre lắt lẻo ----------
export const CaDao: React.FC<SceneProps> = ({dur, lines, sc}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const q = lines[0]; const words = (sc.trich as string).split(' '); const per = (q.e - q.s) / words.length;
  const xx = ip(f, [0, dur], [150, 900]);
  const wob = Math.sin(f / 5) * 3;
  return <AbsoluteFill>
    <Camera dur={dur} z={[1.05, 1.15]} x={[30, -30]}>
      <Sky c={['#F7A98A', '#F3C59A', '#FBE3B8']} />
      <Sun x={540} y={980} r={120} />
      <Palm x={80} y={1200} s={0.9} /><Palm x={1000} y={1180} s={0.8} flip />
      <Svg>
        <rect x={0} y={1180} width={W} height={740} fill="#E9A584" />
        {Array.from({length: 9}).map((_, i) => <path key={i} d={`M${(i * 140 + f * 1.5) % 1300 - 150},${1300 + i * 60} q40,-12 80,0 t80,0`} stroke="#FFE3C4" strokeWidth={5} fill="none" opacity={0.6} />)}
        {/* cầu tre */}
        <path d={`M-20,1250 Q540,${1310 + wob} 1100,1250`} stroke="#6E4A2A" strokeWidth={14} fill="none" />
        <path d={`M-20,1170 Q540,${1220 + wob} 1100,1170`} stroke="#8A5A3C" strokeWidth={8} fill="none" />
        {Array.from({length: 9}).map((_, i) => { const x = i * 135; return <line key={i} x1={x} y1={1150 + Math.sin(i) * 8} x2={x + 20} y2={1520} stroke="#6E4A2A" strokeWidth={12} />; })}
      </Svg>
      <Char src="xu_tomo" x={xx} y={1300} h={400} anim="sway" from="none" shadow={false} />
      <Svg><ellipse cx={200} cy={1700} rx={80} ry={20} fill="#F2B6C8" /><path d="M200,1700 L160,1620 L200,1650 L240,1620Z" fill="#F7C8D6" /><ellipse cx={850} cy={1780} rx={70} ry={18} fill="#6BAE63" /></Svg>
    </Camera>
    <div style={{position: 'absolute', left: 80, top: 450, width: 920, textAlign: 'center', fontFamily: FONT.trich, fontWeight: 600, fontSize: 74, lineHeight: 1.35, color: '#4A2416', background: 'rgba(255,248,236,.82)', borderRadius: 36, padding: '30px 30px 26px', boxSizing: 'border-box', opacity: ip(f, [0, 10], [0, 1])}}>
      {words.map((w, i) => { const t = q.s + i * per; const o = ip(f, [t - 2, t + 6], [0, 1]);
        return <span key={i} style={{opacity: o, display: 'inline-block', transform: `translateY(${(1 - o) * 14}px)`, marginRight: 16}}>{w}</span>; })}
      <div style={{marginTop: 18, fontFamily: FONT.tieuDe, fontWeight: 700, fontSize: 40, color: '#8A3B22', opacity: ip(f, [q.e - 8, q.e + 6], [0, 1])}}>— {sc.sach}</div>
    </div>
  </AbsoluteFill>;
};

// ---------- 4. Má ngủ trước ----------
export const MaNgu: React.FC<SceneProps> = ({dur, lines}) => {
  const f = useCurrentFrame();
  const ngu = wf(lines, 0, 'ngủ');
  return <AbsoluteFill>
    <Camera dur={dur} z={[1.15, 1.25]} y={[0, -40]}>
      <NhaTrua dim={0.12} />
      <QuatMay x={150} y={1450} s={0.75} />
      <Chieu />
      <Svg><g transform={`translate(560,1640) rotate(-90)`}><g transform={`scale(${1 + Math.sin(f / 14) * 0.02})`}>
        <path d="M-55,0 L-60,-200 C-60,-250 60,-250 60,-200 L55,0Z" fill="#7A5A6E" /><circle cx={0} cy={-290} r={48} fill="#7A5A6E" /></g></g></Svg>
      {[0, 1, 2].map(i => { const t = (f + i * 20) % 60;
        return <div key={i} style={{position: 'absolute', left: 260 + t * 2 + i * 20, top: 1420 - t * 4, fontFamily: FONT.tieuDe, fontWeight: 800, fontSize: 50 + i * 14, color: '#fff', opacity: ip(t, [0, 10, 50, 60], [0, 1, 1, 0])}}>z</div>; })}
      <Char src="xu_tinhnghich" x={740} y={1600} h={430} anim="bob" from="pop" delay={ngu} />
      <Char src="do_tinhnghich" x={930} y={1610} h={450} anim="bob" from="pop" delay={ngu + 6} flip />
    </Camera>
    <Pop text="Suỵt!" x={760} y={1020} delay={ngu + 10} size={100} color="#BFF0A8" />
  </AbsoluteFill>;
};

// ---------- 5. Trốn ra đồng ----------
export const TronRa: React.FC<SceneProps> = ({dur, lines}) => {
  const f = useCurrentFrame();
  const mo = wf(lines, 0, 'mở'); const tron = wf(lines, 1);
  const door = ip(f, [mo, mo + 30], [0, 0.35], EIO) + ip(f, [tron, tron + 8], [0, 0.65], EO);
  const step = Math.floor(f / 14) % 2;
  const x = ip(f, [0, tron], [200, 470]) + ip(f, [tron, tron + 20], [0, 500], EO);
  const light = ip(f, [tron, tron + 10], [0, 1]);
  return <AbsoluteFill style={{background: '#2E1F2A'}}>
    <Camera dur={dur} z={[1.1, 1.0]}>
      <Svg>
        <rect x={0} y={0} width={W} height={H} fill="#C79B72" /><rect x={0} y={1380} width={W} height={540} fill="#A87C58" />
        <rect x={560} y={560} width={420} height={830} fill="#FFF7D6" />
        <rect x={560} y={560} width={420} height={830} fill="#9ED8F0" opacity={light} />
        <rect x={560} y={560} width={420} height={830} fill="#FFFBEA" opacity={1 - light * 0.6} />
      </Svg>
      {light > 0 && <div style={{position: 'absolute', left: 560, top: 560, width: 420, height: 830, overflow: 'hidden', opacity: light}}>
        <div style={{position: 'absolute', left: -560, top: -560, width: W, height: H, transform: 'scale(1)'}}><NgoaiDongNen parallax={0} /></div></div>}
      <Svg><g transform={`translate(560,560) scale(${1 - door},1)`}>
        <rect x={0} y={0} width={420} height={830} fill="#7A4A2E" /><rect x={40} y={40} width={340} height={340} fill="#6A3E25" /><rect x={40} y={430} width={340} height={360} fill="#6A3E25" />
        <circle cx={370} cy={430} r={16} fill="#E9B44C" /></g></Svg>
      <Glow x={770} y={1000} r={600 * light} color="#FFF3C4" op={light} id="cua" flicker={false} />
      <Char src={f < tron ? 'do_rut' : 'do_nhay2'} x={x} y={1620} h={500} anim={f < tron ? 'still' : 'jump'} from="none" rot={step ? 4 : -4} flip={f >= tron} />
      <Char src={f < tron ? 'xu_cui' : 'xu_nhay2'} x={x - 190} y={1620} h={470} anim={f < tron ? 'still' : 'jump'} from="none" rot={step ? -4 : 4} />
    </Camera>
    <Pop text="kẹt…" x={720} y={500} delay={mo + 4} size={70} color="#FFE7A8" dur={40} />
    <Pop text="ĐI!" x={540} y={1000} delay={tron + 6} size={140} color="#FFE066" />
  </AbsoluteFill>;
};

// ---------- 6. Ngoài đồng ----------
export const NgoaiDong: React.FC<SceneProps> = ({dur, lines}) => {
  const f = useCurrentFrame();
  const ruot = wf(lines, 1, 'rượt');
  const run = ip(f, [ruot, dur], [0, 1]);
  return <AbsoluteFill>
    <Camera dur={dur} z={[1.1, 1.0]} x={[0, -40]}>
      <NgoaiDongNen />
      <Dieu x={300} y={560} hx={380 - run * 200} hy={1420} />
      <Chuonchuon n={8} />
      <Char src={f < ruot ? 'do_vaytay' : 'do_nhay2'} x={380 - run * 200} y={1720} h={500} anim={f < ruot ? 'bob' : 'jump'} from="left" delay={0} />
      <Char src={f < ruot ? 'xu_tinhnghich' : 'xu_nhay'} x={760 - run * 260} y={1740} h={470} anim={f < ruot ? 'bob' : 'jump'} from="right" delay={6} flip />
      <Svg>{['#E8574A', '#3E7BB8', '#F5C04A'].map((c, i) => <circle key={i} cx={820 + i * 50 - run * 900} cy={1770 + (i % 2) * 20} r={18} fill={c} stroke="#fff" strokeWidth={3} />)}</Svg>
      <Grass y={1920} color="#5E9E48" n={60} h={90} />
    </Camera>
  </AbsoluteFill>;
};

// ---------- 7. Bị la ----------
export const BiLa: React.FC<SceneProps> = ({dur, lines}) => {
  const f = useCurrentFrame();
  const la = wf(lines, 0, 'la');
  return <AbsoluteFill>
    <Camera dur={dur} z={[1.0, 1.12]}>
      <Sky c={['#F59E6B', '#F7C28A', '#FDE3B5']} />
      <Sun x={850} y={900} r={110} />
      <Hills y={1150} color="#C98A6A" amp={40} />
      <NhaQue x={540} y={1300} s={1.3} />
      <Svg><rect x={0} y={1300} width={W} height={620} fill="#D7A97A" /></Svg>
      <Bong x={300} y={1600} s={1.25} kieu="ma" color="#5A3A4A" />
      <Char src="xu_cui" x={590} y={1660} h={430} anim="shake" from="right" delay={0} flip />
      <Char src="do_rut" x={800} y={1670} h={450} anim="shake" from="right" delay={5} flip />
    </Camera>
    <Bubble text="Đi đâu cả trưa hả?!" x={380} y={1000} delay={la - 4} size={54} />
    <Pop text="!!" x={300} y={1180} delay={la} size={110} color="#FF6B5A" dur={50} />
  </AbsoluteFill>;
};

// ---------- 8. Trong mùng ----------
export const TrongMung: React.FC<SceneProps> = ({dur, lines}) => {
  const f = useCurrentFrame();
  const cuoi = wf(lines, 0, 'cười');
  return <AbsoluteFill>
    <Camera dur={dur} z={[1.1, 1.0]} y={[-40, 0]}>
      <Sky c={['#151A44', '#2B2F6B']} />
      <Svg><rect x={640} y={330} width={300} height={300} fill="#0E1335" /><circle cx={840} cy={420} r={40} fill="#FFF3C4" />
        {[0, 1, 2, 3].map(i => <rect key={i} x={660 + i * 70} y={330} width={10} height={300} fill="#3E3570" />)}
        <rect x={0} y={1500} width={W} height={420} fill="#3A3160" /><rect x={60} y={1450} width={960} height={90} fill="#6E5A8A" rx={20} /></Svg>
      <Stars n={20} seed="mg" yMax={500} />
      <Char src="xu_ngai" x={430} y={1500} h={430} anim="bob" from="none" tint={0.25} />
      <Char src="do_tinhnghich" x={650} y={1505} h={450} anim="bob" from="none" tint={0.25} flip />
      <Mung />
      <Svg><g opacity={ip(f, [10, 25], [0, 1])}>
        <circle cx={420} cy={900} r={14} fill="#fff" opacity={0.8} /><circle cx={380} cy={830} r={22} fill="#fff" opacity={0.8} />
        <ellipse cx={330} cy={640} rx={240} ry={150} fill="#BDE6F7" stroke="#fff" strokeWidth={8} /></g></Svg>
      <div style={{position: 'absolute', left: 90, top: 490, width: 480, height: 300, borderRadius: '50%', overflow: 'hidden', opacity: ip(f, [14, 28], [0, 1])}}>
        <div style={{position: 'absolute', left: -300, top: -480, width: W, height: H, transform: 'scale(0.55)', transformOrigin: '540px 960px'}}>
          <NgoaiDongNen parallax={0} /><Dieu x={500} y={700} hx={540} hy={1500} /></div></div>
    </Camera>
    <Pop text="hí hí" x={700} y={1050} delay={cuoi} size={80} color="#FFE7A8" dur={80} />
  </AbsoluteFill>;
};

// ---------- 9. Văn phòng — trúng số ----------
export const VanPhong: React.FC<SceneProps> = ({dur, lines}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const so = wf(lines, 1, 'trúng');
  const tk = spring({frame: f - so + 6, fps, config: {damping: 8, stiffness: 160}});
  return <AbsoluteFill>
    <Camera dur={dur} z={[1.0, 1.1]} drift={0.5}>
      <Sky c={['#DCE6F2', '#C6D3E6']} />
      <Svg>
        <rect x={60} y={420} width={960} height={520} fill="#9EC3E8" /><rect x={60} y={420} width={960} height={520} fill="none" stroke="#F6F8FB" strokeWidth={20} />
        {Array.from({length: 10}).map((_, i) => <rect key={i} x={80 + i * 95} y={940 - (150 + rnd('vp' + i) * 300)} width={80} height={150 + rnd('vp' + i) * 300} fill="#7FA3C8" />)}
        <rect x={0} y={1300} width={W} height={620} fill="#A9B6C9" />
        <rect x={80} y={1240} width={920} height={40} fill="#8A6A4E" /><rect x={110} y={1280} width={30} height={400} fill="#6E543E" /><rect x={940} y={1280} width={30} height={400} fill="#6E543E" />
        <rect x={520} y={930} width={360} height={240} rx={14} fill="#2C3A56" /><rect x={540} y={950} width={320} height={190} rx={8} fill="#BFE0F5" />
        {[0, 1, 2, 3].map(i => <rect key={i} x={560} y={970 + i * 40} width={120 + (i * 70) % 180} height={18} rx={9} fill="#7FA3C8" />)}
        <rect x={680} y={1170} width={40} height={70} fill="#2C3A56" />
        <rect x={250} y={1170} width={70} height={70} rx={10} fill="#fff" /><path d={`M270,${1150 - (f % 30)} q10,-20 0,-40`} stroke="#fff" strokeWidth={5} fill="none" opacity={0.6} />
        <rect x={360} y={1200} width={140} height={40} fill="#E9E2D0" /><rect x={365} y={1180} width={130} height={30} fill="#F2EBDA" />
      </Svg>
      <DongHo x={180} y={1060} s={0.6} gio="12:15" />
      <Bong x={420} y={1300} s={0.95} kieu="tron" color="#4A5674" ngoi />
    </Camera>
    <div style={{position: 'absolute', left: 540, top: 820, transform: `translate(-50%,-50%) rotate(-6deg) scale(${f >= so - 6 ? tk : 0})`, background: '#FFE27A', border: '6px dashed #E8574A',
      borderRadius: 22, padding: '20px 50px', textAlign: 'center', fontFamily: FONT.tieuDe, color: '#C9463B', boxShadow: '0 14px 0 rgba(0,0,0,.2)', whiteSpace: 'nowrap'}}>
      <div style={{fontSize: 96, fontWeight: 800, lineHeight: 1}}>TRÚNG SỐ!</div><div style={{fontSize: 44, fontWeight: 700, color: '#7A3B12'}}>15 phút ngủ trưa</div></div>
    <Svg>{f >= so && Array.from({length: 40}).map((_, i) => { const t = f - so; const x = 540 + (rnd('cf' + i) - 0.5) * t * 28, y = 820 - t * (6 + rnd('cy' + i) * 10) + t * t * 0.4;
      return <rect key={i} x={x} y={y} width={16} height={26} fill={['#E8574A', '#FFD36E', '#6DBE6A', '#3E7BB8'][i % 4]} transform={`rotate(${t * 12 + i * 30} ${x} ${y})`} opacity={ip(t, [40, 60], [1, 0])} />; })}</Svg>
  </AbsoluteFill>;
};

// ---------- 10–11. Trích sách ----------
export const TrichHTB: React.FC<SceneProps> = p => <TrichVo {...p} kieu="sao" />;
export const TrichKaramazov: React.FC<SceneProps> = p => <TrichVo {...p} kieu="vo" />;

// ---------- 12. Võng trưa ----------
export const VongTrua: React.FC<SceneProps> = ({dur, lines}) => {
  const f = useCurrentFrame();
  const sw = Math.sin(f / 22) * 6;
  const nham = wf(lines, 1, 'nhắm');
  return <AbsoluteFill>
    <Camera dur={dur} z={[1.12, 1.0]} y={[40, 0]}>
      <NgoaiDongNen parallax={0.2} />
      <Palm x={150} y={1520} s={1.25} /><Palm x={930} y={1520} s={1.25} flip />
      <Svg><g transform={`rotate(${sw} 540 1080)`}>
        <path d="M195,1080 Q540,1480 885,1080" stroke="#8A5A3C" strokeWidth={6} fill="none" />
        <path d="M250,1150 Q540,1500 830,1150 L830,1180 Q540,1540 250,1180Z" fill={MAU.do} />
        {[0, 1, 2, 3, 4].map(i => <path key={i} d={`M${290 + i * 120},1180 L${300 + i * 116},${1290 + Math.sin(i) * 30}`} stroke="#FFE9C7" strokeWidth={4} />)}
        <g transform="translate(540,1250) rotate(-8)"><path d="M-230,0 C-200,-60 180,-70 220,-10 L200,40 L-210,40Z" fill="#5A4A6E" /><circle cx={-235} cy={-30} r={52} fill="#5A4A6E" /></g>
      </g></Svg>
      {[0, 1].map(i => { const t = (f + i * 30) % 60;
        return <div key={i} style={{position: 'absolute', left: 340 + t * 2, top: 1100 - t * 4, fontFamily: FONT.tieuDe, fontWeight: 800, fontSize: 56, color: '#fff', opacity: f > nham ? ip(t, [0, 10, 50, 60], [0, 1, 1, 0]) : 0}}>z</div>; })}
      <Char src="xu_cuoi2" x={330} y={1760} h={430} anim="bob" from="bottom" delay={6} />
      <QuatMo x={430} y={1500} s={0.8} />
      <Char src="do_ok" x={780} y={1770} h={450} anim="bob" from="bottom" delay={12} flip />
      <Chuonchuon n={3} seed="vt" />
    </Camera>
  </AbsoluteFill>;
};

// ---------- 13. Giấc mơ ----------
export const GiacMo: React.FC<SceneProps> = ({dur, lines}) => {
  const f = useCurrentFrame();
  const doi = wf(lines, 1, 'đợi');
  return <AbsoluteFill>
    <Camera dur={dur} z={[1.25, 1.0]} y={[-60, 0]}>
      <NgoaiDongNen parallax={0.3} />
      <Tint color="#FFD6E8" op={0.22} />
      <Dieu x={720} y={560} hx={640} hy={1420} />
      <Fireflies n={30} seed="gm" area={[0, 300, W, 1600]} color="#FFFFFF" size={0.8} />
      <Chuonchuon n={5} seed="gm" />
      <Char src="xu_nhay" x={400} y={1700} h={470} anim="hop" from="bottom" delay={doi - 12} />
      <Char src="do_vaytay" x={680} y={1710} h={500} anim="wave" from="bottom" delay={doi - 6} flip />
    </Camera>
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 55%, rgba(255,255,255,0) 50%, rgba(255,240,250,.65) 100%)'}} />
    <Bubble text="Ra chơi nè!" x={720} y={1150} delay={doi + 10} size={52} />
  </AbsoluteFill>;
};

export const CANH: Record<string, React.FC<SceneProps>> = {KeThu, MaRu, CaDao, MaNgu, TronRa, NgoaiDong, BiLa, TrongMung, VanPhong, TrichHTB, TrichKaramazov, VongTrua, GiacMo, KetKenh: KetChung};
