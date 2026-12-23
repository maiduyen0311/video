// Tập 3 · Đêm cúp điện — 13 cảnh.
import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig, spring, Img, staticFile} from 'remotion';
import {W, H, ip, EO, EIO, EB, Camera, Svg, Sky, Stars, Moon, Cloud, Fireflies, Glow, Hills, Grass, Palm, NhaQue, DenDau, Chong,
  TiviCu, QuatMo, Char, Bong, Pop, Bubble, FONT, outline, MAU, rnd} from '../kit';
import {SceneProps} from '../types';
import {wf, Sfx, TitleCard, YearBadge, Tint} from './chung';

// ---------- nền dùng chung trong tập ----------
const PhongCu: React.FC<{dark?: number}> = ({dark = 0}) => <>
  <Sky c={['#F4C98B', '#E9A96B']} />
  {/* gạch bông dưới sàn */}
  <Svg><defs><pattern id="gach" width="120" height="120" patternUnits="userSpaceOnUse">
    <rect width="120" height="120" fill="#E8D3B0" /><circle cx="60" cy="60" r="34" fill="none" stroke="#C47B5A" strokeWidth="10" /><circle cx="60" cy="60" r="10" fill="#4E8C8A" />
    <path d="M0,0 L30,0 L0,30Z M120,0 L90,0 L120,30Z M0,120 L30,120 L0,90Z M120,120 L90,120 L120,90Z" fill="#4E8C8A" /></pattern></defs>
    <rect x={0} y={1380} width={W} height={H - 1380} fill="url(#gach)" />
    <rect x={0} y={1360} width={W} height={26} fill="#B57D52" />
    {/* cửa sổ song sắt nhìn ra đêm */}
    <rect x={640} y={560} width={330} height={360} fill="#1E2452" /><circle cx={880} cy={650} r={40} fill="#FFF3C4" />
    {[0, 1, 2, 3, 4].map(i => <rect key={i} x={660 + i * 70} y={560} width={10} height={360} fill="#4F6E4A" />)}
    <rect x={630} y={550} width={350} height={380} fill="none" stroke="#7A4A2E" strokeWidth={20} />
    {/* lịch treo tường */}
    <rect x={140} y={600} width={170} height={210} fill="#fff" rx={6} /><rect x={140} y={600} width={170} height={52} fill={MAU.do} rx={6} />
    <text x={225} y={760} textAnchor="middle" fontFamily={FONT.tieuDe} fontWeight={800} fontSize={90} fill={MAU.do}>15</text>
    <text x={225} y={638} textAnchor="middle" fontFamily={FONT.tieuDe} fontWeight={700} fontSize={30} fill="#fff">THÁNG 6</text>
    <rect x={300} y={1080} width={480} height={300} fill="#8A5A3C" rx={10} /><rect x={320} y={1100} width={210} height={250} fill="#7A4E32" rx={6} /><rect x={550} y={1100} width={210} height={250} fill="#7A4E32" rx={6} />
  </Svg>
  <Tint color="#0B0C26" op={dark * 0.82} />
</>;

const DemXom: React.FC<{lights: number[]; starsOp?: number}> = ({lights, starsOp = 1}) => <>
  <Sky c={['#0E1335', '#26306B', '#4B3F7E']} stops={[0, 60, 100]} />
  <div style={{opacity: starsOp}}><Stars n={90} seed="xom" yMax={1000} /></div>
  <Moon x={820} y={520} r={80} />
  <Cloud x={100} y={430} s={0.8} speed={0.3} color="#3A3F78" op={0.8} />
  <Hills y={1180} color="#1D2350" amp={70} seed={2} />
  <Palm x={110} y={1360} s={1.05} dark /><Palm x={1000} y={1330} s={0.9} flip dark />
  <NhaQue x={200} y={1400} s={0.72} dark lit={lights[0]} />
  <NhaQue x={545} y={1440} s={0.9} dark lit={lights[1]} />
  <NhaQue x={890} y={1400} s={0.72} dark lit={lights[2]} />
  <Svg><rect x={0} y={1440} width={W} height={H} fill="#1A1838" /><path d="M0,1560 Q540,1500 1080,1560 L1080,1920 L0,1920Z" fill="#232046" /></Svg>
  <Grass y={1450} color="#151433" n={70} h={50} />
</>;

const HienDemNen: React.FC<{lamp?: number}> = ({lamp = 1}) => <>
  <Sky c={['#121838', '#2C2C68', '#56458A']} />
  <Stars n={70} seed="hien" yMax={820} />
  <Moon x={240} y={420} r={70} />
  <Palm x={940} y={1080} s={1} flip dark />
  <Svg>
    {/* mái hiên + cột */}
    <path d="M-40,140 L1120,140 L1120,250 L-40,330Z" fill="#3B2A3E" /><path d="M-40,330 L1120,250 L1120,280 L-40,360Z" fill="#2A1E2E" />
    <rect x={60} y={330} width={46} height={1000} fill="#4A3446" /><rect x={960} y={270} width={46} height={1060} fill="#4A3446" />
    {/* tường nhà phía sau */}
    <rect x={106} y={900} width={854} height={420} fill="#3A3354" /><rect x={420} y={960} width={210} height={360} fill="#241E38" rx={6} />
    {/* nền hiên */}
    <path d="M-40,1320 L1120,1320 L1120,1920 L-40,1920Z" fill="#5B4664" /><path d="M-40,1320 L1120,1320 L1120,1350 L-40,1350Z" fill="#6E5677" />
  </Svg>
  <Glow x={540} y={1180} r={720} color="#FFB45C" op={0.75 * lamp} id="hien" />
  <Chong x={540} y={1480} s={1.15} dark />
  <DenDau x={720} y={1420} s={0.95} lit={lamp} />
</>;

// ---------- 1. Tivi tắt ----------
export const TiviTat: React.FC<SceneProps> = ({dur, lines, tl}) => {
  const f = useCurrentFrame();
  const off = wf(lines, 1, 'cúp');
  const dark = ip(f, [off, off + 4], [0, 1]);
  const scared = f > off;
  return <AbsoluteFill>
    <Camera dur={dur} z={[1.02, 1.12]} y={[0, -30]}>
      <PhongCu dark={dark} />
      <TiviCu x={540} y={1000} s={1.05} on={1 - dark} />
      <Glow x={540} y={1000} r={650} color="#9FD8FF" op={(1 - dark) * 0.7} id="tv" />
      <Char src={scared ? 'xu_ngacnhien' : 'xu_cuoi2'} x={250} y={1760} h={540} delay={4} anim={scared ? 'shake' : 'bob'} tint={dark * 0.7} />
      <Char src={scared ? 'do_ngacnhien2' : 'do_ok'} x={840} y={1760} h={570} delay={10} anim={scared ? 'shake' : 'bob'} tint={dark * 0.7} flip />
    </Camera>
    <TitleCard so={tl.so} ten={tl.ten} delay={6} out={off - 14} />
    <Pop text="PHỤT!" x={540} y={930} delay={off} size={150} />
    <YearBadge text="1997" x={190} y={980} delay={16} />
    <Sfx at={off - 1} src={`tap/${tl.id}/sfx_phut.wav`} vol={0.55} />
  </AbsoluteFill>;
};

// ---------- 2. Cả xóm cúp điện ----------
export const CupDien: React.FC<SceneProps> = ({dur, lines}) => {
  const f = useCurrentFrame();
  const off = wf(lines, 0, 'phụt');
  const lights = [0, 1, 2].map(i => 1 - ip(f, [off + i * 5, off + i * 5 + 3], [0, 1]));
  const b = wf(lines, 1, 'ủa');
  return <AbsoluteFill>
    <Camera dur={dur} z={[1.12, 1.0]} x={[40, -20]}>
      <DemXom lights={lights} starsOp={ip(f, [off, off + 30], [0.45, 1])} />
      {lights.map((l, i) => <Glow key={i} x={[200, 545, 890][i]} y={[1290, 1300, 1290][i]} r={260} op={l * 0.8} id={'w' + i} flicker={false} />)}
      <Char src="xu_tomo" x={420} y={1790} h={430} delay={6} anim="bob" tint={0.35} />
      <Char src="do_suynghi" x={680} y={1800} h={450} delay={12} anim="bob" tint={0.35} flip />
    </Camera>
    <Bubble text="Ủa?!" x={230} y={1080} delay={b} />
    <Bubble text="Cúp điện rồi!" x={560} y={1000} delay={b + 8} tail="right" />
    <Bubble text="Ơ kìa…" x={880} y={1090} delay={b + 16} />
    <Sfx at={off} src="tap/tap03/sfx_tach.wav" vol={0.4} />
  </AbsoluteFill>;
};

// ---------- 3. Đèn dầu + chõng tre ----------
export const DenDauCanh: React.FC<SceneProps> = ({dur, lines}) => {
  const f = useCurrentFrame();
  const lit = wf(lines, 0, 'đèn') + 6;
  const l = ip(f, [lit, lit + 10], [0, 1]);
  const chong = wf(lines, 1);
  const cx = ip(f, [chong, chong + 50], [1500, 540], EO);
  return <AbsoluteFill style={{background: '#0B0A1C'}}>
    <Camera dur={dur} z={[1.25, 1.0]} y={[-80, 0]}>
      <Svg><rect x={0} y={0} width={W} height={H} fill="#16122C" /><rect x={0} y={1320} width={W} height={600} fill="#221A36" />
        <rect x={300} y={1150} width={480} height={34} fill="#3A2A2A" /><rect x={330} y={1184} width={24} height={150} fill="#3A2A2A" /><rect x={726} y={1184} width={24} height={150} fill="#3A2A2A" /></Svg>
      <Glow x={540} y={1000} r={950 * l} color="#FFB45C" op={l} id="dd" />
      <DenDau x={540} y={1150} s={1.5} lit={l} />
      <Bong x={230} y={1330} s={1.15} kieu="ma" color={`rgba(40,26,50,${0.6 + 0.4 * l})`} />
      <Char src="xu_cui" x={790} y={1330} h={400} delay={lit} anim="bob" from="pop" tint={0.15} flip />
      <div style={{position: 'absolute', left: 0, top: 0, transform: `translateX(${cx - 540}px)`}}>
        <Chong x={540} y={1640} s={1} />
        <Bong x={840} y={1640} s={0.95} kieu="ba" color="#2A1E36" />
      </div>
    </Camera>
    <Pop text="Tách!" x={640} y={880} delay={lit - 4} size={80} dur={30} color="#FFF1B0" />
    <Sfx at={lit - 5} src="tap/tap03/sfx_tach.wav" vol={0.5} />
  </AbsoluteFill>;
};

// ---------- 4. Ra hiên ----------
export const HienDem: React.FC<SceneProps> = ({dur}) => {
  const f = useCurrentFrame();
  return <AbsoluteFill>
    <Camera dur={dur} z={[1.2, 1.0]} y={[60, 0]}>
      <HienDemNen />
      <Fireflies n={14} seed="hd" area={[100, 900, 1000, 1300]} size={0.8} />
      {[0, 1, 2].map(i => {
        const x = ip(f, [i * 18, i * 18 + 90], [-200 - i * 140, 160 + i * 170], EO);
        return <Bong key={i} x={x} y={1330} s={0.55} kieu={i === 1 ? 'hang' : 'ma'} color="#1A1430" />;
      })}
      <Char src="xu_cuoi2" x={430} y={1450} h={440} delay={8} anim="bob" tint={0.1} />
      <Char src="do_tinhnghich" x={640} y={1455} h={460} delay={14} anim="bob" tint={0.1} flip />
      <QuatMo x={330} y={1240} s={0.7} />
    </Camera>
    <Pop text="rôm rả!" x={800} y={760} delay={Math.round(dur * 0.55)} size={70} color="#FFE7A8" rot={6} />
  </AbsoluteFill>;
};

// ---------- 5. Bà ngoại kể chuyện ma ----------
const Ma: React.FC<{x: number; y: number; s?: number; delay?: number}> = ({x, y, s = 1, delay = 0}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const sp = spring({frame: f - delay, fps, config: {damping: 9}});
  const t = f - delay;
  return <Svg><g transform={`translate(${x + Math.sin(t / 12) * 30},${y + Math.sin(t / 8) * 18}) scale(${s * sp})`} opacity={0.92}>
    <path d={`M-80,40 C-90,-80 -50,-140 0,-140 C50,-140 90,-80 80,40 Q60,${20 + Math.sin(t / 3) * 10} 40,40 Q20,${60 + Math.sin(t / 3 + 1) * 10} 0,40 Q-20,${20 + Math.sin(t / 3 + 2) * 10} -40,40 Q-60,60 -80,40Z`} fill="#F4F1FF" />
    <ellipse cx={-28} cy={-60} rx={12} ry={18} fill="#2A2447" /><ellipse cx={28} cy={-60} rx={12} ry={18} fill="#2A2447" />
    <ellipse cx={0} cy={-18} rx={16} ry={20} fill="#2A2447" /><circle cx={-50} cy={-30} r={10} fill="#FFB8C8" opacity={0.8} /><circle cx={50} cy={-30} r={10} fill="#FFB8C8" opacity={0.8} />
  </g></Svg>;
};

export const ChuyenMa: React.FC<SceneProps> = ({dur, lines}) => {
  const f = useCurrentFrame();
  const ma = wf(lines, 0, 'ma');
  const so = wf(lines, 1, 'sợ');
  return <AbsoluteFill>
    <Camera dur={dur} z={[1.0, 1.15]} x={[0, 30]}>
      <HienDemNen />
      {/* bong bóng tưởng tượng */}
      <Svg><g opacity={ip(f, [ma - 10, ma + 5], [0, 1])}>
        <circle cx={300} cy={930} r={16} fill="#E9E4FF" opacity={0.7} /><circle cx={350} cy={860} r={26} fill="#E9E4FF" opacity={0.7} />
        <ellipse cx={560} cy={700} rx={330} ry={210} fill="#2E2557" stroke="#E9E4FF" strokeWidth={8} strokeDasharray="22 14" />
      </g></Svg>
      <Ma x={560} y={730} s={1} delay={ma} />
      <Bong x={230} y={1480} s={1.05} kieu="ngoai" ngoi color="#251A33" />
      <QuatMo x={330} y={1180} s={0.9} />
      <Char src={f > so ? 'xu_ngacnhien2' : 'xu_tomo'} x={600} y={1480} h={420} delay={0} from="none" anim={f > so ? 'shake' : 'bob'} tint={0.12} flip />
      <Char src={f > so ? 'do_ngacnhien' : 'do_suynghi'} x={830} y={1485} h={440} delay={0} from="none" anim={f > so ? 'shake' : 'bob'} tint={0.12} flip />
    </Camera>
    <Pop text="Ú òa!" x={760} y={560} delay={so} size={110} color="#C9F1FF" />
  </AbsoluteFill>;
};

// ---------- 6. Bắt đom đóm ----------
const Chai: React.FC<{x: number; y: number; n: number}> = ({x, y, n}) => {
  const f = useCurrentFrame();
  return <Svg><g transform={`translate(${x},${y}) rotate(${Math.sin(f / 9) * 8})`}>
    <circle cx={0} cy={-60} r={160} fill="#F6FF9E" opacity={0.18 + n * 0.02} />
    <rect x={-48} y={-130} width={96} height={140} rx={30} fill="#CFE8E4" opacity={0.55} stroke="#fff" strokeWidth={4} />
    <rect x={-22} y={-160} width={44} height={34} fill="#B88A55" rx={6} />
    {Array.from({length: n}).map((_, i) => <circle key={i} cx={Math.sin(f / 7 + i * 2) * 26} cy={-60 + Math.cos(f / 9 + i) * 40} r={7} fill="#F6FF9E" opacity={0.5 + 0.5 * Math.sin(f / 4 + i)} />)}
  </g></Svg>;
};

export const DomDom: React.FC<SceneProps> = ({dur}) => {
  const f = useCurrentFrame();
  const x = 540 + Math.sin(f / 22) * 220;
  return <AbsoluteFill>
    <Camera dur={dur} z={[1.05, 1.15]} x={[0, -40]}>
      <Sky c={['#0C1230', '#1E2A5C', '#34407A']} />
      <Stars n={80} seed="dd" yMax={900} />
      <Hills y={1100} color="#182A40" amp={80} seed={4} parallax={0.3} />
      <Hills y={1300} color="#13263A" amp={60} seed={7} parallax={0.6} />
      <Svg><rect x={0} y={1400} width={W} height={600} fill="#10223A" /></Svg>
      <Fireflies n={45} seed="dom" area={[0, 700, W, 1650]} size={1.2} />
      <Char src="do_nhay" x={x} y={1680} h={520} anim="jump" from="bottom" tint={0.12} flip={Math.cos(f / 22) < 0} />
      <Chai x={x + 150} y={1520 - Math.max(0, Math.sin(((f % 40) / 40) * Math.PI * 1.25)) * 110} n={Math.min(14, Math.floor(f / 8))} />
      <Grass y={1700} color="#0C1A2C" n={70} h={80} />
    </Camera>
  </AbsoluteFill>;
};

// ---------- 7. Đếm sao ----------
export const DemSao: React.FC<SceneProps> = ({dur, lines}) => {
  const f = useCurrentFrame();
  const d0 = wf(lines, 0, 'đếm');
  const nums = ['1', '2', '3', '…', '47', '48', '…', '99', '100?'];
  return <AbsoluteFill>
    <Camera dur={dur} z={[1.1, 1.0]} y={[-120, 40]}>
      <Sky c={['#0A0F2E', '#1D2560', '#4A3C84']} />
      <Stars n={160} seed="ds" yMax={1250} size={1.1} delayIn={0} />
      <Svg>{/* sao băng */}
        {[0, 1].map(i => { const t0 = 30 + i * 70; const p = ip(f, [t0, t0 + 24], [0, 1]);
          return <line key={i} x1={900 - p * 600} y1={200 + i * 180 + p * 260} x2={900 - p * 600 + 120} y2={200 + i * 180 + p * 260 - 50} stroke="#FFF7D6" strokeWidth={5} strokeLinecap="round" opacity={p > 0 && p < 1 ? 1 - p : 0} />; })}
      </Svg>
      {nums.map((n, i) => <Pop key={i} text={n} x={200 + rnd('nx' + i) * 680} y={360 + rnd('ny' + i) * 650} delay={d0 + i * 9} size={70} color="#FFF3B0" rot={rnd('nr' + i) * 20 - 10} dur={50} />)}
      <Hills y={1500} color="#151B3C" amp={40} seed={9} />
      <Chong x={540} y={1640} s={1.05} dark />
      <Char src={f > dur * 0.75 ? 'xu_ngai' : 'xu_tomo'} x={520} y={1610} h={470} anim="bob" from="none" tint={0.2} />
    </Camera>
  </AbsoluteFill>;
};

// ---------- 8. Trích sách ----------
export const TrichSach: React.FC<SceneProps> = ({dur, lines, sc}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const open = spring({frame: f - 4, fps, config: {damping: 14}});
  const q = lines[1];
  const words = (sc.trich as string).split(' ');
  const per = (q.e - q.s) / words.length;
  return <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #FFF3DA 0%, #F1D3A4 60%, #C99A6B 100%)'}}>
    <Camera dur={dur} z={[1.0, 1.06]}>
      <Fireflies n={24} seed="bui" area={[0, 200, W, 1800]} color="#FFFFFF" size={0.5} />
      <div style={{position: 'absolute', left: 90, top: 470, width: 900, height: 1020, transform: `rotate(${-2 + (1 - open) * 8}deg) scale(${0.7 + open * 0.3})`, opacity: open,
        background: 'repeating-linear-gradient(180deg, #FFFDF6 0, #FFFDF6 78px, #B9D3EA 78px, #B9D3EA 81px)', borderRadius: 14, boxShadow: '0 18px 30px rgba(90,50,20,.3)'}}>
        <div style={{position: 'absolute', left: 110, top: 0, bottom: 0, width: 4, background: '#F0A0A0'}} />
        {[160, 500, 840].map(y => <div key={y} style={{position: 'absolute', left: 36, top: y, width: 34, height: 34, borderRadius: '50%', background: '#E9D7B8'}} />)}
      </div>
      <div style={{position: 'absolute', left: 230, top: 560, width: 700, textAlign: 'left', fontFamily: FONT.trich, fontSize: 64, lineHeight: '81px', color: '#2E4A7A', transform: `rotate(-2deg)`, opacity: open}}>
        <span style={{fontSize: 130, lineHeight: '81px', color: MAU.cam, display: 'block', height: 81}}>“</span>
        {words.map((w, i) => { const t = q.s + i * per; const o = ip(f, [t - 2, t + 6], [0, 1]);
          return <span key={i} style={{opacity: o, display: 'inline-block', transform: `translateY(${(1 - o) * 16}px)`, marginRight: 14}}>{w}</span>; })}
        <div style={{marginTop: 30, textAlign: 'right', fontFamily: FONT.tieuDe, fontSize: 42, fontWeight: 700, color: MAU.nau, opacity: ip(f, [q.e - 10, q.e + 5], [0, 1])}}>— {sc.sach}</div>
      </div>
      <Glow x={880} y={1600} r={420} color="#FFB45C" op={0.6} id="sach" />
      <DenDau x={880} y={1720} s={1.1} />
    </Camera>
  </AbsoluteFill>;
};

// ---------- 9. Cái tươi sáng ----------
export const TuoiSang: React.FC<SceneProps> = ({dur, lines}) => {
  const f = useCurrentFrame();
  const l2 = wf(lines, 1, 'sát');
  const pts = Array.from({length: 18}).map((_, i) => [80 + rnd('ts' + i) * 920, 1050 + rnd('tsy' + i) * 420]);
  return <AbsoluteFill>
    <Camera dur={dur} z={[1.45, 1.0]} y={[-160, 0]}>
      <Sky c={['#151A44', '#3A3A7A', '#8A5E8E']} />
      <Stars n={80} seed="tsg" yMax={900} />
      <Moon x={540} y={560} r={95} />
      <Hills y={1100} color="#22214A" amp={50} seed={3} />
      {pts.map(([x, y], i) => <React.Fragment key={i}>
        <Glow x={x} y={y} r={110 + 30 * Math.sin(f / 9 + i)} color="#FFB45C" op={ip(f, [i * 3, i * 3 + 20], [0, 0.9])} id={'ts' + i} />
        <Svg><circle cx={x} cy={y} r={9} fill="#FFE4A3" opacity={ip(f, [i * 3, i * 3 + 20], [0, 1])} /></Svg>
      </React.Fragment>)}
      <Svg>{/* các đốm sáng nối thành sợi chỉ ấm */}
        <path d={`M${pts.map(p => p.join(',')).join(' L')}`} stroke="#FFD58A" strokeWidth={3} fill="none" opacity={0.6}
          strokeDasharray={6000} strokeDashoffset={ip(f, [l2, l2 + 60], [6000, 0])} />
      </Svg>
      <Char src="xu_cuoi2" x={420} y={1780} h={430} anim="bob" from="bottom" delay={l2 - 10} tint={0.1} />
      <Char src="do_cuoi" x={650} y={1785} h={450} anim="bob" from="bottom" delay={l2 - 4} tint={0.1} flip />
    </Camera>
  </AbsoluteFill>;
};

// ---------- 10. Thành phố bây giờ ----------
const PhongMoi: React.FC<{apart?: number; dim?: number}> = ({apart = 0, dim = 0}) => {
  const f = useCurrentFrame();
  return <>
    <Sky c={['#DDE6F2', '#C3D0E3']} />
    <Svg>
      <rect x={90} y={380} width={900} height={560} fill="#1B2445" rx={10} />
      {Array.from({length: 14}).map((_, i) => { const h = 150 + rnd('cty' + i) * 330; const x = 100 + i * 64;
        return <g key={i}><rect x={x} y={940 - h} width={56} height={h} fill="#2C3A66" />
          {Array.from({length: Math.floor(h / 42)}).map((_, j) => <rect key={j} x={x + 10} y={940 - h + 14 + j * 42} width={14} height={18} fill="#FFE59A" opacity={rnd(`w${i}${j}`) > 0.4 ? 0.9 : 0.15} />)}</g>; })}
      <rect x={80} y={370} width={920} height={580} fill="none" stroke="#F6F8FB" strokeWidth={22} rx={10} />
      <rect x={0} y={1350} width={W} height={570} fill="#B9C3D3" />
      {/* sofa */}
      <rect x={110} y={1140} width={860} height={150} rx={50} fill="#7F93B8" /><rect x={80} y={1250} width={920} height={150} rx={40} fill="#8FA3C6" />
    </Svg>
    {[0, 1, 2].map(i => { const x = 260 + i * 280 + (i - 1) * apart * 120;
      return <React.Fragment key={i}>
        <Bong x={x} y={1330} s={0.95} kieu={(['tron', 'ma', 'tron'] as const)[i]} color="#3C4664" ngoi />
        <Glow x={x + 40} y={1030} r={150} color="#7FC4FF" op={0.9} id={'ph' + i} flicker={false} />
        <Svg><rect x={x + 22} y={1040} width={46} height={80} rx={8} fill="#BFE6FF" transform={`rotate(-12 ${x + 45} ${1080})`} /></Svg>
        <Pop text={['99+', '♥', '…'][i]} x={x + 70} y={900} delay={20 + i * 14} size={46} color="#fff" rot={0} dur={9999} />
      </React.Fragment>; })}
    <Tint color="#0A1A3A" op={dim} />
  </>;
};

export const ThanhPho: React.FC<SceneProps> = ({dur, lines}) => {
  const f = useCurrentFrame();
  const xa = wf(lines, 1, 'xa');
  return <AbsoluteFill>
    <Camera dur={dur} z={[1.0, 1.12]} drift={0.5}>
      <PhongMoi apart={ip(f, [wf(lines, 1), xa + 10], [0, 1], EIO)} dim={0.12} />
    </Camera>
    <YearBadge text="2026" x={170} y={560} delay={6} />
    <AbsoluteFill style={{backdropFilter: 'saturate(0.7)'}} />
  </AbsoluteFill>;
};

// ---------- 11. Tắt đèn, ra hiên ----------
export const TatDen: React.FC<SceneProps> = ({dur, lines}) => {
  const f = useCurrentFrame();
  const tat = wf(lines, 1, 'tắt'), cat = wf(lines, 1, 'cất'), hien = wf(lines, 1, 'hiên');
  const dark = ip(f, [tat + 4, tat + 9], [0, 0.78]);
  const toHien = ip(f, [hien - 6, hien + 16], [0, 1], EIO);
  return <AbsoluteFill>
    <div style={{position: 'absolute', inset: 0, opacity: 1 - toHien}}>
      <Camera dur={dur} z={[1.12, 1.2]} drift={0.4}><PhongMoi dim={dark} /></Camera>
      <Pop text="Thử nha?" x={540} y={1560} delay={Math.round(lines[0].s + 10)} size={80} color="#FFE07A" dur={Math.round(tat - lines[0].s)} />
      {/* điện thoại bay vào giỏ */}
      {[0, 1, 2].map(i => { const p = ip(f, [cat + i * 4, cat + i * 4 + 18], [0, 1], EIO);
        return <Svg key={i}><rect x={300 + i * 280 + (540 - 300 - i * 280) * p} y={1060 + (1600 - 1060) * p - Math.sin(p * Math.PI) * 300} width={46} height={80} rx={8} fill="#BFE6FF" opacity={p > 0 ? 1 : 0} transform={`rotate(${p * 360} ${300 + i * 280} 1100)`} /></Svg>; })}
      <Svg><path d="M420,1580 L660,1580 L630,1700 L450,1700Z" fill="#C8975E" opacity={ip(f, [cat - 10, cat], [0, 1])} /></Svg>
    </div>
    <div style={{position: 'absolute', inset: 0, opacity: toHien, transform: `scale(${1.15 - toHien * 0.15})`}}>
      <HienDemNen />
      <Bong x={250} y={1470} s={0.85} kieu="ba" color="#2A1E36" ngoi />
      <Bong x={850} y={1470} s={0.85} kieu="ma" color="#2A1E36" ngoi flip />
      <Char src="xu_nhay2" x={440} y={1470} h={430} delay={hien} anim="hop" tint={0.08} />
      <Char src="do_vaytay" x={650} y={1475} h={450} delay={hien + 6} anim="bob" tint={0.08} flip />
      <Fireflies n={18} seed="td" area={[100, 700, 1000, 1300]} />
      <Bubble text="Hồi xưa nha…" x={540} y={820} delay={Math.round(lines[2].s)} tail="none" size={52} />
    </div>
    <Sfx at={tat + 3} src="tap/tap03/sfx_tach.wav" vol={0.5} />
  </AbsoluteFill>;
};

// ---------- 12. Bầu trời sao ----------
export const BauTroiSao: React.FC<SceneProps> = ({dur, lines}) => {
  const f = useCurrentFrame();
  const l2 = wf(lines, 1, 'ngôi');
  // trái tim bằng sao
  const heart = Array.from({length: 22}).map((_, i) => { const t = (i / 22) * Math.PI * 2;
    return [540 + 16 * Math.pow(Math.sin(t), 3) * 17, 640 - (13 * Math.cos(t) - 5 * Math.cos(2 * t) - 2 * Math.cos(3 * t) - Math.cos(4 * t)) * 17]; });
  return <AbsoluteFill>
    <Camera dur={dur} z={[1.0, 1.1]} y={[80, 0]}>
      <Sky c={['#0B1030', '#2A2F70', '#7A5A9A', '#E79A86']} stops={[0, 45, 80, 100]} />
      <Stars n={180} seed="bts" yMax={1300} size={1.15} />
      <Svg>
        {heart.map(([x, y], i) => <circle key={i} cx={x} cy={y} r={ip(f, [l2 + i * 2, l2 + i * 2 + 8], [0, 9])} fill="#FFF3C4" />)}
        <path d={`M${heart.map(p => p.join(',')).join(' L')}Z`} stroke="#FFE7A8" strokeWidth={3} fill="none" opacity={0.7}
          strokeDasharray={3000} strokeDashoffset={ip(f, [l2 + 10, l2 + 70], [3000, 0])} />
      </Svg>
      <Glow x={540} y={640} r={420} color="#FFE7A8" op={ip(f, [l2 + 40, l2 + 80], [0, 0.6])} id="tim" />
      <Svg><path d="M-50,1920 L-50,1560 Q540,1380 1130,1560 L1130,1920Z" fill="#1E1C3E" /></Svg>
      <Char src="xu_nhay" x={400} y={1610} h={470} anim="hop" from="bottom" delay={6} tint={0.15} />
      <Char src="do_vaytay" x={680} y={1610} h={490} anim="wave" from="bottom" delay={12} tint={0.15} flip />
    </Camera>
  </AbsoluteFill>;
};

// ---------- 13. Kết ----------
export const KetKenh: React.FC<SceneProps> = ({dur, lines, tl}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const s1 = spring({frame: f - 4, fps, config: {damping: 10}});
  const s2 = spring({frame: f - 22, fps, config: {damping: 11}});
  const s3 = spring({frame: f - Math.round(lines[0].e) - 4, fps, config: {damping: 11}});
  return <AbsoluteFill>
    <Sky c={['#FFE3B3', '#F7B98A', '#E88B78']} />
    <Cloud x={100} y={380} s={1} speed={0.5} /><Cloud x={700} y={300} s={0.7} speed={0.35} />
    <Fireflies n={20} seed="kt" area={[0, 300, W, 1500]} color="#FFFFFF" size={0.6} />
    <div style={{position: 'absolute', left: 540, top: 620, transform: `translate(-50%,-50%) scale(${s1}) rotate(${Math.sin(f / 25) * 2}deg)`}}>
      <Img src={staticFile('logo.png')} style={{width: 420, height: 420, borderRadius: '50%', boxShadow: '0 16px 0 rgba(0,0,0,.18)'}} />
    </div>
    <div style={{position: 'absolute', left: 90, top: 900, width: 900, transform: `scale(${s2})`, background: '#FFFBF2', borderRadius: 40, padding: '34px 40px',
      boxShadow: '0 14px 0 rgba(120,60,30,.25)', textAlign: 'center', fontFamily: FONT.tieuDe}}>
      <div style={{fontSize: 64, fontWeight: 800, color: '#7A3B12', lineHeight: 1.15}}>Hồi nhỏ, nhà bạn cúp điện thì làm gì?</div>
      <div style={{fontSize: 42, fontWeight: 600, color: MAU.reu, marginTop: 14}}>Kể Hiên Rừng Nhỏ nghe dưới bình luận nha 💬</div>
    </div>
    {tl.tiep_thi && <div style={{position: 'absolute', left: 540, top: 1270, transform: `translate(-50%,0) scale(${s3}) rotate(-2deg)`, background: MAU.vang, borderRadius: 24,
      padding: '14px 28px', fontFamily: FONT.tieuDe, fontWeight: 700, fontSize: 36, color: '#5A2E0E', whiteSpace: 'nowrap', border: '4px solid #fff'}}>🏮 {tl.tiep_thi}</div>}
    <Char src="xu_cuoi" x={330} y={1840} h={440} anim="hop" from="bottom" delay={10} />
    <Char src="do_vaytay" x={750} y={1840} h={460} anim="wave" from="bottom" delay={16} flip />
    <Sfx at={2} src="tap/tap03/sfx_ting.wav" vol={0.35} />
  </AbsoluteFill>;
};

export const CANH: Record<string, React.FC<SceneProps>> = {TiviTat, CupDien, DenDau: DenDauCanh, HienDem, ChuyenMa, DomDom, DemSao, TrichSach, TuoiSang, ThanhPho, TatDen, BauTroiSao, KetKenh};
