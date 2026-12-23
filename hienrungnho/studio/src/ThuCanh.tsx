import React from 'react';
import {AbsoluteFill, Sequence, useCurrentFrame} from 'remotion';
import {Nv} from './rig';
import {Camera, Svg, ip, EO} from './kit';
import {NhaTrua, Chieu, QuatMay, DongHo, NgoaiDongNen, Chuonchuon} from './canh/trua-he';
import './fonts';

const Phong: React.FC = () => {
  const f = useCurrentFrame();
  const dx = ip(f, [40, 150], [1250, 700], EO);
  return <AbsoluteFill><Camera dur={150} z={[1.12, 1.0]}>
    <NhaTrua /><DongHo x={300} y={720} s={0.9} /><QuatMay x={930} y={1450} s={0.75} /><Chieu />
    <Nv who="xu" x={330} y={1640} s={1.25} act="sleep" flip />
    {[0, 1, 2].map(i => { const t = (f + i * 20) % 60;
      return <div key={i} style={{position: 'absolute', left: 780 + t * 2, top: 1260 - t * 4, fontFamily: 'Baloo2', fontWeight: 800, fontSize: 48 + i * 10, color: '#fff', opacity: ip(t, [0, 10, 50, 60], [0, 1, 1, 0])}}>z</div>; })}
    <Nv who="ma" x={150} y={1700} s={1.3} act="sitfan" hold="quatmo" />
    <Nv who="do" x={dx} y={1440} s={1.1} act="sneak" flip />
  </Camera></AbsoluteFill>;
};

const Dong: React.FC = () => {
  const f = useCurrentFrame();
  const x1 = ip(f, [0, 150], [-60, 720]), x2 = ip(f, [0, 150], [-420, 330]);
  const hx = x2 + 60, hy = 1700 - 420;
  const kx = 760 + Math.sin(f / 25) * 40, ky = 520 + Math.cos(f / 31) * 30;
  return <AbsoluteFill><Camera dur={150} z={[1.05, 1.0]}>
    <NgoaiDongNen parallax={1.2} />
    <Chuonchuon n={6} />
    <Svg><path d={`M${hx},${hy} Q${(hx + kx) / 2 + 60},${(hy + ky) / 2 + 90} ${kx},${ky + 60}`} stroke="#fff" strokeWidth={3} fill="none" />
      <g transform={`translate(${kx},${ky}) rotate(${Math.sin(f / 18) * 10})`}><path d="M0,-70 L52,0 L0,80 L-52,0Z" fill="#E8574A" /><path d="M0,-70 L0,80 M-52,0 L52,0" stroke="#FFE9C7" strokeWidth={4} />
        <path d={`M0,80 Q${-30 + Math.sin(f / 6) * 20},140 10,190 Q${40 + Math.sin(f / 7) * 20},240 0,300`} stroke="#FFD36E" strokeWidth={7} fill="none" /></g></Svg>
    <Nv who="xu" x={x2} y={1700} s={1.25} act="kite" hold="dieu" />
    <Nv who="do" x={x1} y={1720} s={1.3} act="run" />
  </Camera></AbsoluteFill>;
};

export const ThuCanh: React.FC = () => <AbsoluteFill>
  <Sequence durationInFrames={150}><Phong /></Sequence>
  <Sequence from={150} durationInFrames={150}><Dong /></Sequence>
</AbsoluteFill>;
