import React from 'react';
import {AbsoluteFill} from 'remotion';
import {Nv} from './rig';
import {Sky} from './kit';
import './fonts';
const lab = (t: string, x: number, y: number) => <div style={{position: 'absolute', left: x - 150, top: y, width: 300, textAlign: 'center', fontFamily: 'Baloo2', fontWeight: 700, fontSize: 30, color: '#5A2E0E'}}>{t}</div>;
export const ThuRig: React.FC = () => <AbsoluteFill>
  <Sky c={['#CFEAF7', '#FFF1D6']} />
  <Nv who="do" x={180} y={520} act="wave" />{lab('Đô · vẫy tay', 180, 540)}
  <Nv who="xu" x={540} y={520} act="cheer" />{lab('Xu · reo', 540, 540)}
  <Nv who="do" x={900} y={520} act="run" />{lab('Đô · chạy', 900, 540)}
  <Nv who="ma" x={180} y={1150} act="sitfan" hold="quatmo" />{lab('Má · ngồi quạt', 180, 1170)}
  <Nv who="xu" x={600} y={1150} act="sleep" />{lab('Xu · ngủ', 540, 1170)}
  <Nv who="do" x={900} y={1150} act="sneak" />{lab('Đô · rón rén', 900, 1170)}
  <Nv who="ba" x={180} y={1800} act="walk" />{lab('Ba · đi', 180, 1820)}
  <Nv who="ngoai" x={540} y={1800} act="talk" />{lab('Ngoại · kể', 540, 1820)}
  <Nv who="xu" x={900} y={1800} act="kite" hold="dieu" />{lab('Xu · thả diều', 900, 1820)}
</AbsoluteFill>;
