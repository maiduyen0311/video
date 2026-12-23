import React from 'react';
import {AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Sequence, Easing} from 'remotion';

const F = "'Segoe UI Black','Segoe UI',sans-serif";

// Lớp mây/núi trôi parallax
const Layer: React.FC<{y: number; speed: number; color: string; h: number; seed: number}> = ({y, speed, color, h, seed}) => {
  const f = useCurrentFrame();
  const pts: string[] = [];
  for (let i = 0; i <= 40; i++) {
    const x = i * 60;
    const yy = y - h * (0.5 + 0.5 * Math.sin(i * 0.7 + seed) * Math.cos(i * 0.31 + seed * 2));
    pts.push(`${x},${yy}`);
  }
  const off = -((f * speed) % 600);
  return (
    <svg width={2400} height={1080} style={{position: 'absolute', left: off}}>
      <polygon points={`0,1080 ${pts.join(' ')} 2400,1080`} fill={color} />
    </svg>
  );
};

const Countdown: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const n = 3 - Math.floor(f / fps);
  const local = f % fps;
  const s = spring({frame: local, fps, config: {damping: 9, stiffness: 160}});
  const o = interpolate(local, [0, 8, 45, 60], [0, 1, 1, 0]);
  if (n < 1) return null;
  return (
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center'}}>
      <div style={{fontFamily: F, fontSize: 380, color: '#ffd23f', opacity: o, transform: `scale(${0.3 + s * 0.9}) rotate(${(1 - s) * -25}deg)`,
        textShadow: '0 12px 0 #c2410c, 0 24px 40px rgba(0,0,0,.4)'}}>{n}</div>
    </AbsoluteFill>
  );
};

const Title: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const words = ['Đô', '&', 'Xu', 'PHIÊU', 'LƯU!'];
  return (
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', flexDirection: 'row', gap: 30, flexWrap: 'wrap', padding: 200}}>
      {words.map((w, i) => {
        const s = spring({frame: f - i * 5, fps, config: {damping: 8, stiffness: 140}});
        const wob = Math.sin((f - i * 5) / 9) * 3;
        return (
          <span key={i} style={{fontFamily: F, fontSize: 170, color: i < 3 ? '#fff' : '#ffd23f', display: 'inline-block',
            transform: `translateY(${(1 - s) * 300}px) scale(${s}) rotate(${wob}deg)`, textShadow: '0 10px 0 #1e3a8a, 0 20px 30px rgba(0,0,0,.35)'}}>{w}</span>
        );
      })}
    </AbsoluteFill>
  );
};

export const Intro: React.FC = () => {
  const f = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  // camera dolly + rung nhẹ khi "xuất phát"
  const zoom = interpolate(f, [0, 3 * fps, 3.4 * fps, durationInFrames], [1, 1.08, 1.35, 1.15], {easing: Easing.inOut(Easing.cubic), extrapolateRight: 'clamp'});
  const shake = f > 3 * fps && f < 3.6 * fps ? Math.sin(f * 2.1) * 10 : 0;
  const flash = interpolate(f, [3 * fps, 3.1 * fps, 3.5 * fps], [0, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const reveal = spring({frame: f - 3.3 * fps, fps, config: {damping: 14}});
  return (
    <AbsoluteFill style={{background: 'linear-gradient(#5ec8f2, #c9f0ff)', overflow: 'hidden'}}>
      <AbsoluteFill style={{transform: `scale(${zoom}) translateX(${shake}px)`}}>
        <Layer y={700} speed={1.2} color="#9bd4a8" h={260} seed={1} />
        <Layer y={850} speed={3} color="#5aa469" h={180} seed={4} />
        <Layer y={1000} speed={6} color="#2f6b3a" h={120} seed={7} />
      </AbsoluteFill>
      <AbsoluteFill style={{opacity: reveal, transform: `scale(${1.3 - 0.3 * reveal})`}}>
        <Img src={staticFile('bia.jpg')} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </AbsoluteFill>
      <Sequence durationInFrames={3 * fps}><Countdown /></Sequence>
      <Sequence from={Math.round(3.6 * fps)}><Title /></Sequence>
      <AbsoluteFill style={{background: 'white', opacity: flash}} />
    </AbsoluteFill>
  );
};
