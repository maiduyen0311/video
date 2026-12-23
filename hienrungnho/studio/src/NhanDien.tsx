// Logo (ảnh đại diện) + ảnh bìa Facebook cho Hiên Rừng Nhỏ.
import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {FONT, outline, LaCay, MAU} from './kit';
import './fonts';

const Cay: React.FC<{x: number; y: number; s?: number; c1: string; c2: string}> = ({x, y, s = 1, c1, c2}) =>
  <g transform={`translate(${x},${y}) scale(${s})`}>
    <rect x={-22} y={-20} width={44} height={260} fill="#7A4E2B" rx={14} />
    <circle cx={0} cy={-150} r={170} fill={c1} /><circle cx={-120} cy={-60} r={120} fill={c1} /><circle cx={120} cy={-70} r={125} fill={c1} />
    <circle cx={-40} cy={-200} r={90} fill={c2} opacity={0.6} /><circle cx={70} cy={-110} r={70} fill={c2} opacity={0.5} />
  </g>;

/** Cảnh minh họa trong logo: hiên nhà nhỏ dưới tán cây lúc chiều. */
const CanhLogo: React.FC = () =>
  <svg width={1080} height={1080} viewBox="0 0 1080 1080" style={{position: 'absolute', inset: 0}}>
    <defs>
      <linearGradient id="lgSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#FFD9A0" /><stop offset="0.6" stopColor="#FFC27A" /><stop offset="1" stopColor="#F6A26B" /></linearGradient>
      <radialGradient id="lgLamp"><stop offset="0" stopColor="#FFE9A8" stopOpacity="0.95" /><stop offset="1" stopColor="#FFB45C" stopOpacity="0" /></radialGradient>
      <clipPath id="lgClip"><circle cx="540" cy="540" r="470" /></clipPath>
    </defs>
    <g clipPath="url(#lgClip)">
      <rect width="1080" height="1080" fill="url(#lgSky)" />
      <circle cx="540" cy="560" r="150" fill="#FFE9B0" opacity="0.9" />
      <path d="M0,760 Q270,690 540,730 T1080,700 L1080,1080 L0,1080Z" fill="#8CC57A" />
      <path d="M0,840 Q300,790 600,820 T1080,800 L1080,1080 L0,1080Z" fill="#6BAE63" />
      <Cay x={150} y={620} s={1.25} c1="#3E7B4F" c2="#5FA060" />
      <Cay x={940} y={600} s={1.3} c1="#356E46" c2="#5A9A5A" />
      {/* hiên: mái, cột, sàn */}
      <path d="M250,560 L540,430 L830,560Z" fill="#C4573F" /><path d="M230,560 L850,560 L850,590 L230,590Z" fill="#8E3B2A" />
      <rect x={290} y={590} width={500} height={270} fill="#F2D9A6" />
      <rect x={300} y={590} width={24} height={280} fill="#8A5A3C" /><rect x={756} y={590} width={24} height={280} fill="#8A5A3C" />
      <rect x={480} y={660} width={120} height={200} fill="#7A4A2E" rx={6} />
      <rect x={250} y={860} width={580} height={40} fill="#B57D52" />
      <circle cx="400" cy="640" r="120" fill="url(#lgLamp)" />
      <line x1="400" y1="590" x2="400" y2="615" stroke="#5A3A22" strokeWidth="5" />
      <rect x="380" y="615" width="40" height="50" rx="12" fill="#E8574A" /><rect x="388" y="625" width="24" height="30" rx="8" fill="#FFD36E" />
    </g>
  </svg>;

export const Logo: React.FC<{chu?: boolean}> = ({chu = true}) =>
  <AbsoluteFill style={{background: chu ? '#FFF6E5' : 'transparent'}}>
    <div style={{position: 'absolute', left: 40, top: 40, width: 1000, height: 1000, borderRadius: '50%', background: '#FFF6E5', border: '14px solid #8A5A3C'}} />
    <CanhLogo />
    <div style={{position: 'absolute', left: 540, top: 1040, width: 1, height: 1}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: 940, height: 940, borderRadius: '50%', transform: 'translate(-50%,-100%)', overflow: 'hidden', clipPath: 'circle(470px at 470px 470px)'}}>
        <Img src={staticFile('nv/xu_dung.png')} style={{position: 'absolute', height: 560, left: 250, top: 330}} />
        <Img src={staticFile('nv/do_dung.png')} style={{position: 'absolute', height: 610, left: 470, top: 300}} />
      </div>
    </div>
    <div style={{position: 'absolute', inset: 40, borderRadius: '50%', border: '10px dashed rgba(255,255,255,.55)', margin: 26}} />
    {chu && <div style={{position: 'absolute', left: 540, top: 880, transform: 'translate(-50%,-50%) rotate(-3deg)'}}>
      <div style={{background: MAU.do, borderRadius: 30, padding: '6px 46px 12px', border: '8px solid #FFF6E5', boxShadow: '0 12px 0 rgba(0,0,0,.18)',
        fontFamily: FONT.tieuDe, fontWeight: 800, fontSize: 112, color: '#FFF6E5', whiteSpace: 'nowrap', display: 'flex', alignItems: 'center', gap: 14}}>
        <LaCay size={86} color="#BFF0A8" />Hiên Rừng Nhỏ</div>
    </div>}
  </AbsoluteFill>;

/** Ảnh bìa Facebook 1640×624 (nội dung chính nằm giữa để khỏi bị cắt trên điện thoại). */
export const Banner: React.FC = () =>
  <AbsoluteFill>
    <svg width={1640} height={624} viewBox="0 0 1640 624" style={{position: 'absolute', inset: 0}}>
      <defs>
        <linearGradient id="bnSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#FFE3B3" /><stop offset="0.7" stopColor="#FFC98F" /><stop offset="1" stopColor="#F6A97A" /></linearGradient>
        <radialGradient id="bnLamp"><stop offset="0" stopColor="#FFE9A8" stopOpacity="0.9" /><stop offset="1" stopColor="#FFB45C" stopOpacity="0" /></radialGradient>
      </defs>
      <rect width="1640" height="624" fill="url(#bnSky)" />
      <circle cx="1120" cy="380" r="110" fill="#FFEDB8" />
      {[[180, 110, 1], [700, 70, 0.7], [1380, 120, 0.85]].map(([x, y, s], i) => <g key={i} transform={`translate(${x},${y}) scale(${s})`} fill="#fff" opacity="0.9">
        <ellipse cx="0" cy="30" rx="150" ry="40" /><circle cx="-55" cy="10" r="52" /><circle cx="20" cy="-8" r="68" /><circle cx="85" cy="18" r="44" /></g>)}
      <path d="M0,430 Q400,360 820,410 T1640,390 L1640,624 L0,624Z" fill="#9CCB7E" />
      {/* ruộng lúa: các luống */}
      <path d="M0,480 Q820,430 1640,470 L1640,624 L0,624Z" fill="#7DB860" />
      {Array.from({length: 18}).map((_, i) => <path key={i} d={`M${i * 100 - 40},624 Q${i * 100 + 40},520 ${i * 95 + 60},470`} stroke="#6AA653" strokeWidth="6" fill="none" />)}
      {/* cây dừa trái */}
      <g transform="translate(110,470)"><path d="M0,0 C20,-150 -10,-300 30,-400" stroke="#9B6B43" strokeWidth="26" fill="none" strokeLinecap="round" />
        <g transform="translate(30,-400)">{[-150, -110, -60, -20, 20, 60, 105, 150].map((a, i) => <path key={i} transform={`rotate(${a})`} d="M0,0 C60,-30 140,-20 210,30 C140,0 60,0 0,8Z" fill="#4E9A50" />)}</g></g>
      {/* nhà có hiên bên phải */}
      <g transform="translate(1500,500) scale(0.85)">
        <path d="M-240,-180 L0,-300 L240,-180Z" fill="#C4573F" /><rect x="-250" y="-185" width="500" height="26" fill="#8E3B2A" />
        <rect x="-200" y="-160" width="400" height="190" fill="#F2D9A6" /><rect x="-190" y="-160" width="20" height="200" fill="#8A5A3C" /><rect x="170" y="-160" width="20" height="200" fill="#8A5A3C" />
        <rect x="-50" y="-110" width="100" height="140" fill="#7A4A2E" rx="5" /><rect x="-230" y="30" width="460" height="26" fill="#B57D52" />
        <circle cx="-110" cy="-110" r="110" fill="url(#bnLamp)" /><rect x="-128" y="-130" width="36" height="44" rx="10" fill="#E8574A" /><rect x="-120" y="-120" width="20" height="24" rx="6" fill="#FFD36E" />
      </g>
      {/* diều */}
      <g transform="translate(470,110) rotate(-12)"><path d="M0,-50 L38,0 L0,60 L-38,0Z" fill="#E8574A" /><path d="M0,-50 L0,60 M-38,0 L38,0" stroke="#fff" strokeWidth="3" />
        <path d="M0,60 Q-20,110 10,150 Q35,190 0,230" stroke="#FFD36E" strokeWidth="5" fill="none" /></g>
      <path d="M470,170 Q400,300 470,320" stroke="#fff" strokeWidth="2" fill="none" opacity="0.8" />
    </svg>
    <Img src={staticFile('nv/xu_nhay2.png')} style={{position: 'absolute', height: 300, left: 210, top: 270}} />
    <Img src={staticFile('nv/do_nhay2.png')} style={{position: 'absolute', height: 310, left: 380, top: 255}} />
    <div style={{position: 'absolute', left: 1000, top: 140, transform: 'translateX(-50%)', textAlign: 'center', whiteSpace: 'nowrap', display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
      <div style={{fontFamily: FONT.tieuDe, fontWeight: 800, fontSize: 118, color: '#FFF8EC', lineHeight: 1.1, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 16, ...outline('#7A3B12', 22)}}>
        <LaCay size={84} />Hiên Rừng Nhỏ</div>
      <div style={{marginTop: 18, display: 'inline-block', background: MAU.do, color: '#FFF6E5', borderRadius: 22, padding: '8px 30px', fontFamily: FONT.tieuDe, fontWeight: 700, fontSize: 40, transform: 'rotate(-1.5deg)'}}>
        Kể chuyện · Chữa lành · Tìm niềm vui</div>
      <div style={{marginTop: 14, fontFamily: FONT.tieuDe, fontWeight: 700, fontSize: 30, color: '#5A2E0E', display: 'inline-block', background: 'rgba(255,248,236,.85)', borderRadius: 20, padding: '4px 22px'}}>Ngồi xuống hiên, nghe một câu chuyện nhỏ mỗi ngày</div>
    </div>
  </AbsoluteFill>;
