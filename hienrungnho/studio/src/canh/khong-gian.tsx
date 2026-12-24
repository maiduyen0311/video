// Không gian 2.5D: máy quay có chiều sâu, nhân vật bước đi, màu phim xưa cho cảnh quá khứ.
import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame, random} from 'remotion';
import {W, H, ip, EIO, rnd, Svg} from '../kit';

// ================= Máy quay =================
/** Mốc máy quay: [khung, x, y, độ phóng]. Toạ độ (x, y) là điểm của cảnh nằm giữa khung hình. */
export type Moc = [number, number, number, number];
type Cam = {x: number; y: number; s: number};
type Ctx = {cam: Cam; p: number; goc: [number, number]};
const CamCtx = React.createContext<Ctx>({cam: {x: W / 2, y: H / 2, s: 1}, p: 1, goc: [W / 2, H / 2]});

/** Một lớp có độ sâu p: p = 1 là mặt phẳng nhân vật, p < 1 ở xa (trôi chậm, phóng ít), p > 1 ở gần máy (trôi nhanh, mờ nét).
 *  Khi máy đứng ở giữa (540, 960, x1) mọi lớp khớp đúng như bản vẽ phẳng. */
const bienDoi = (cam: Cam, p: number, goc: [number, number]) => {
  const s = 1 + (cam.s - 1) * p;
  return {s, cx: goc[0] + (cam.x - goc[0]) * p, cy: goc[1] + (cam.y - goc[1]) * p};
};

export const Lop: React.FC<{p: number; mo?: number; children: React.ReactNode}> = ({p, mo, children}) => {
  const {cam, p: p0, goc} = React.useContext(CamCtx);
  const a = bienDoi(cam, p0, goc), b = bienDoi(cam, p, goc);
  // ánh xạ từ toạ độ của lớp cha sang lớp này (cả hai đều dùng toạ độ cảnh)
  const k = b.s / a.s, tx = a.cx - W / 2 / a.s - k * (b.cx - W / 2 / b.s), ty = a.cy - H / 2 / a.s - k * (b.cy - H / 2 / b.s);
  const blur = mo ?? (p > 1 ? (p - 1) * 9 : 0);
  return <CamCtx.Provider value={{cam, p, goc}}>
    <AbsoluteFill style={{transform: `translate(${tx}px,${ty}px) scale(${k})`, transformOrigin: '0 0', filter: blur > .2 ? `blur(${blur}px)` : undefined}}>{children}</AbsoluteFill>
  </CamCtx.Provider>;
};

/** Máy quay đi qua các mốc, rung tay rất nhẹ, xoay theo hướng lia để thấy chiều sâu.
 *  goc: điểm của cảnh mà mọi lớp luôn khớp nhau (nên đặt ở chỗ nhân vật đứng), mặc định giữa khung. */
export const May: React.FC<{moc: Moc[]; goc?: [number, number]; children: React.ReactNode}> = ({moc, goc = [W / 2, H / 2], children}) => {
  const f = useCurrentFrame();
  const at = (t: number, k: 1 | 2 | 3) => {
    if (t <= moc[0][0]) return moc[0][k];
    for (let i = 1; i < moc.length; i++) if (t <= moc[i][0]) return ip(t, [moc[i - 1][0], moc[i][0]], [moc[i - 1][k], moc[i][k]], EIO);
    return moc[moc.length - 1][k];
  };
  const s = at(f, 3), x = at(f, 1) + Math.sin(f / 41) * 3, y = at(f, 2) + Math.cos(f / 47) * 2.5;
  const vx = (at(f + 1, 1) - at(f - 1, 1)) / 2, vs = (at(f + 1, 3) - at(f - 1, 3)) / 2;
  const yaw = Math.max(-2.2, Math.min(2.2, vx * .35)) + Math.sin(f / 67) * .25, pitch = Math.cos(f / 59) * .2 - vs * 30;
  const cam = {x, y, s};
  const t = bienDoi(cam, 1, goc);
  return <AbsoluteFill style={{perspective: 2200, overflow: 'hidden'}}>
    <AbsoluteFill style={{transform: `rotateY(${yaw}deg) rotateX(${Math.max(-1.5, Math.min(1.5, pitch))}deg) scale(1.02)`}}>
      <CamCtx.Provider value={{cam, p: 1, goc}}>
        <AbsoluteFill style={{transform: `translate(${W / 2 - t.cx * t.s}px,${H / 2 - t.cy * t.s}px) scale(${t.s})`, transformOrigin: '0 0'}}>{children}</AbsoluteFill>
      </CamCtx.Provider>
    </AbsoluteFill>
  </AbsoluteFill>;
};

// ================= Nhân vật =================
/** Người bước đi, bóng dưới chân co giãn theo nhịp. x, y là điểm chạm đất.
 *  kieu 'tach': hình đã vẽ dáng sải bước nghiêng (nhún, đổ người tới). 'lac': hình đứng nhìn thẳng (dồn trọng lượng trái phải theo nhịp bước). */
export const Buoc: React.FC<{src: string; x: number; y: number; h: number; flip?: boolean; op?: number; tint?: number; hong?: number; sai?: number; nhip?: number; shadow?: boolean; kieu?: 'tach' | 'lac'}> =
  ({src, x, y, h, flip, op = 1, tint = 0, hong = .56, sai = 7, nhip = 4.6, shadow = true, kieu = 'tach'}) => {
    const f = useCurrentFrame(); const t = f / nhip, b = Math.sin(t), up = Math.abs(Math.cos(t));
    const bob = -up * h * .016;
    const loc = tint ? `brightness(${1 - tint * .55}) saturate(${1 - tint * .3}) sepia(${tint * .25})` : undefined;
    if (kieu === 'lac') {   // dồn trọng lượng qua từng chân: nghiêng quanh bàn chân, nhún lên giữa mỗi bước, hơi nén khi chạm đất
      const nen = 1 - (1 - up) ** 4 * .025;
      return <div style={{position: 'absolute', left: x + b * h * .012, top: y, opacity: op}}>
        {shadow && <div style={{position: 'absolute', left: -h * .17, top: -h * .028, width: h * .34, height: h * .056, borderRadius: '50%', background: 'rgba(40,20,0,.26)', filter: 'blur(5px)', transform: `scaleX(${.9 + up * .12})`}} />}
        <Img src={staticFile(`nv/${src}.png`)} style={{position: 'absolute', height: h, left: 0, bottom: 0, transformOrigin: '50% 100%', filter: loc,
          transform: `translateX(-50%) translateY(${bob * 1.4}px) rotate(${b * 3.2}deg) scale(${(flip ? -1 : 1) * (2 - nen)}, ${nen})`}} />
      </div>;
    }
    // dáng nghiêng đã vẽ sẵn bước chân: nhún hai lần mỗi chu kỳ, đổ người về trước khi đẩy chân, nén nhẹ lúc chạm đất
    const nen = 1 - (1 - up) ** 4 * .02;
    return <div style={{position: 'absolute', left: x, top: y, opacity: op}}>
      {shadow && <div style={{position: 'absolute', left: -h * .17, top: -h * .028, width: h * .34, height: h * .056, borderRadius: '50%', background: 'rgba(40,20,0,.26)', filter: 'blur(5px)', transform: `scaleX(${.9 + up * .12})`}} />}
      <Img src={staticFile(`nv/${src}.png`)} style={{position: 'absolute', height: h, left: 0, bottom: 0, transformOrigin: '50% 100%', filter: loc,
        transform: `translateX(-50%) translateY(${bob}px) rotate(${(flip ? -1 : 1) * (1.2 + up * 1.1)}deg) scale(${(flip ? -1 : 1) * (2 - nen)}, ${nen})`}} />
    </div>;
  };

/** Người đứng/ngồi yên mà vẫn sống: thở (ngực phồng nhẹ), đầu nghiêng chậm, thỉnh thoảng nhích người. */
export const Song: React.FC<{src: string; x: number; y: number; h: number; flip?: boolean; op?: number; tint?: number; seed?: number; shadow?: boolean; vao?: number}> =
  ({src, x, y, h, flip, op = 1, tint = 0, seed = 0, shadow = true, vao}) => {
    const f = useCurrentFrame(); const t = f + seed * 37;
    const tho = Math.sin(t / 22) * .012, nghieng = Math.sin(t / 53) * 1.1 + Math.sin(t / 19) * .3;
    const nhich = Math.max(0, Math.sin(t / 97 + seed)) ** 6 * 6;
    const hien = vao === undefined ? 1 : ip(f, [vao, vao + 10], [0, 1]);
    return <div style={{position: 'absolute', left: x, top: y, opacity: op * hien}}>
      {shadow && <div style={{position: 'absolute', left: -h * .2, top: -h * .03, width: h * .4, height: h * .06, borderRadius: '50%', background: 'rgba(40,20,0,.24)', filter: 'blur(5px)'}} />}
      <Img src={staticFile(`nv/${src}.png`)} style={{position: 'absolute', height: h, left: 0, bottom: 0, transformOrigin: '50% 100%',
        transform: `translateX(-50%) translateX(${nhich}px) rotate(${nghieng}deg) scale(${(flip ? -1 : 1) * (1 - tho * .4)}, ${1 + tho})`,
        filter: tint ? `brightness(${1 - tint * .55}) saturate(${1 - tint * .3}) sepia(${tint * .25})` : undefined}} />
    </div>;
  };

/** Đi từ (x0, y0) tới (x1, y1) trong khoảng khung [a, b], rồi đứng lại (đổi sang hình đứng nếu có). Càng xuống gần máy (y lớn) càng to. */
export const DiToi: React.FC<{src: string; dung?: string; a: number; b: number; x0: number; y0: number; x1: number; y1: number; h: number; h0?: number; flip?: boolean; seed?: number; sai?: number; kieu?: 'tach' | 'lac'}> =
  ({src, dung, a, b, x0, y0, x1, y1, h, h0, flip, seed, sai, kieu = 'lac'}) => {
    const f = useCurrentFrame(); const p = ip(f, [a, b], [0, 1]), q = ip(p, [0, 1], [0, 1], EIO) * .35 + p * .65;
    const x = x0 + (x1 - x0) * q, y = y0 + (y1 - y0) * q, hh = h0 === undefined ? h * (1 + (y - y1) / 2600) : h0 + (h - h0) * q;
    if (f < b) return <Buoc src={src} x={x} y={y} h={hh} flip={flip} sai={sai} kieu={kieu} />;
    const xong = ip(f, [b, b + 8], [0, 1]);
    return <>{xong < 1 && <Buoc src={src} x={x} y={y} h={hh} flip={flip} op={1 - xong} sai={sai} kieu={kieu} />}<Song src={dung ?? src} x={x1} y={y1} h={h} flip={flip} seed={seed} op={xong} /></>;
  };

// ================= Ánh sáng, bụi, tiền cảnh =================
/** Vệt nắng xiên chiếu qua hiên, lay nhẹ như có tán lá phía trên. */
export const TiaNang: React.FC<{x?: number; y?: number; goc?: number; n?: number; mau?: string; op?: number}> = ({x = 1200, y = 300, goc = 34, n = 5, mau = '#FFF1BF', op = .5}) => {
  const f = useCurrentFrame();
  return <Svg style={{mixBlendMode: 'screen'}}>
    <defs><linearGradient id="tia" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor={mau} stopOpacity={.9} /><stop offset="100%" stopColor={mau} stopOpacity={0} /></linearGradient>
      <filter id="tiaMo"><feGaussianBlur stdDeviation="18" /></filter></defs>
    <g transform={`translate(${x},${y}) rotate(${goc})`} filter="url(#tiaMo)">
      {Array.from({length: n}).map((_, i) => { const w = 60 + rnd('tw' + i) * 140, o = op * (.45 + .55 * (.5 + .5 * Math.sin(f / (40 + i * 9) + i * 2)));
        return <rect key={i} x={-500 + i * 210 + rnd('tx' + i) * 80} y={0} width={w} height={2100} fill="url(#tia)" opacity={o} />; })}
    </g>
  </Svg>;
};

/** Bụi lấp lánh trôi trong nắng (đặt trong một Lop để có độ sâu). */
export const Bui: React.FC<{n?: number; seed?: string; vung?: [number, number, number, number]; mau?: string; to?: number}> = ({n = 40, seed = 'bui', vung = [-300, 300, 1400, 1700], mau = '#FFF4C9', to = 1}) => {
  const f = useCurrentFrame(); const [x0, y0, x1, y1] = vung;
  return <Svg>{Array.from({length: n}).map((_, i) => {
    const sx = rnd(seed + 'x' + i), sy = rnd(seed + 'y' + i), v = .15 + rnd(seed + 'v' + i) * .35;
    const x = x0 + ((sx * (x1 - x0) + f * v * .6 + Math.sin(f / 40 + i) * 30) % (x1 - x0) + (x1 - x0)) % (x1 - x0);
    const y = y0 + ((sy * (y1 - y0) - f * v + Math.cos(f / 33 + i) * 20) % (y1 - y0) + (y1 - y0)) % (y1 - y0);
    const nhay = .35 + .65 * (.5 + .5 * Math.sin(f / 9 + i * 3));
    return <circle key={i} cx={x} cy={y} r={(1.5 + rnd(seed + 'r' + i) * 3.5) * to} fill={mau} opacity={nhay * .8} />;
  })}</Svg>;
};

/** Lá chuối/cành cây ở sát máy quay (tiền cảnh mờ), đung đưa. goc: 'trai' | 'phai'. */
export const LaGan: React.FC<{goc: 'trai' | 'phai'; y?: number; s?: number; mau?: string}> = ({goc, y = 0, s = 1, mau = '#3F6B37'}) => {
  const f = useCurrentFrame(); const lat = goc === 'phai';
  const g = Math.sin(f / 37) * 3 + Math.sin(f / 13) * .8;
  return <Svg><g transform={`translate(${lat ? W + 120 : -120},${y}) scale(${lat ? -s : s},${s}) rotate(${g})`}>
    {[[-20, 0], [10, 1], [38, 2], [65, 3], [-48, 4]].map(([a, i]) => <g key={i} transform={`rotate(${a + Math.sin(f / (21 + i * 4) + i) * 2.5})`}>
      <path d="M0,0 C120,-60 330,-50 470,20 C330,30 140,50 0,10Z" fill={i % 2 ? mau : '#4F7D43'} />
      <path d="M0,4 C150,-12 320,0 470,20" stroke="#2E5128" strokeWidth={5} fill="none" opacity={.6} />
    </g>)}
  </g></Svg>;
};

/** Khóm cỏ sát đáy khung hình (tiền cảnh). */
export const CoGan: React.FC<{y?: number; x0?: number; x1?: number; seed?: string; mau?: string}> = ({y = 2000, x0 = -400, x1 = 1500, seed = 'cg', mau = '#5C8A45'}) => {
  const f = useCurrentFrame();
  return <Svg>{Array.from({length: 40}).map((_, i) => { const v = rnd(seed + i), x = v < .5 ? x0 + v * 2 * (x0 + 650 - x0) : x1 - (v - .5) * 2 * 650, h = 160 + rnd(seed + 'h' + i) * 260, l = Math.sin(f / 25 + i) * 10 + (rnd(seed + 'l' + i) - .5) * 60;
    return <path key={i} d={`M${x - 14},${y} Q${x + l * .4},${y - h * .6} ${x + l},${y - h} Q${x + l * .3},${y - h * .5} ${x + 14},${y}Z`} fill={i % 3 ? mau : '#476E37'} />; })}</Svg>;
};

// ================= Màu hiện tại =================
/** Bọc cảnh hiện tại: sáng hơn, màu tươi và trong hơn, quần áo rực hơn, để tách hẳn với màu phim xưa. */
export const HienTai: React.FC<{children: React.ReactNode}> = ({children}) =>
  <AbsoluteFill style={{filter: 'brightness(1.13) saturate(1.3) contrast(1.04)'}}>{children}</AbsoluteFill>;

// ================= Màu phim xưa =================
/** Bọc cảnh quá khứ: bớt màu, ngả nâu vàng, phim hơi rung khung, chớp sáng, vết xước, bụi, viền tối.
 *  muc: 0..1 mức "xưa" (1 = đậm). */
export const PhimXua: React.FC<{muc?: number; children: React.ReactNode}> = ({muc = 1, children}) => {
  const f = useCurrentFrame(); const k = Math.floor(f / 2);
  const chop = 1 + (random('chop' + k) - .5) * .06 * muc;
  const rx = (random('rx' + k) - .5) * 2.2 * muc, ry = (random('ry' + k) - .5) * 2.2 * muc;
  const loc = `saturate(${1 - .62 * muc}) sepia(${.42 * muc}) contrast(${1 + .08 * muc}) brightness(${chop})`;
  return <AbsoluteFill style={{overflow: 'hidden', background: '#2A2018'}}>
    <AbsoluteFill style={{filter: loc, transform: `translate(${rx}px,${ry}px)`}}>{children}</AbsoluteFill>
    {/* ánh vàng cũ + viền tối kiểu ống kính xưa */}
    <AbsoluteFill style={{background: '#C99A5B', opacity: .16 * muc, mixBlendMode: 'multiply'}} />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse 72% 60% at 50% 52%, rgba(0,0,0,0) 55%, rgba(40,24,10,.6) 100%)', opacity: muc}} />
    {/* hạt phim dày hơn lớp chung */}
    <AbsoluteFill style={{backgroundImage: `url(${staticFile('hat_phim.png')})`, backgroundPosition: `${(k * 263) % 512}px ${(k * 149) % 512}px`, opacity: .22 * muc, mixBlendMode: 'overlay'}} />
    {/* vết xước dọc và đốm bụi, đổi mỗi 2 khung */}
    <Svg>{Array.from({length: 3}).map((_, i) => { const v = random('xv' + k + i); return v < .45 * muc ? <line key={i} x1={random('xx' + k + i) * W} y1={0} x2={random('xx' + k + i) * W + (random('xs' + k + i) - .5) * 30} y2={H} stroke={v < .2 ? '#FFF6E0' : '#2A1A0E'} strokeWidth={1 + random('xw' + k + i) * 2} opacity={.25 + v * .4} /> : null; })}
      {Array.from({length: 6}).map((_, i) => { const v = random('bv' + k + i); return v < .35 * muc ? <ellipse key={i} cx={random('bx' + k + i) * W} cy={random('by' + k + i) * H} rx={2 + v * 9} ry={1.5 + random('bq' + k + i) * 6} fill={v < .15 ? '#FFF3D6' : '#1E140C'} opacity={.5} /> : null; })}</Svg>
  </AbsoluteFill>;
};

// ================= Nền tranh "cảnh nhà xưa" =================
/** Tranh gốc 1152x864 được tách lớp (cong-cu/tach_lop_nen.py) và đặt vào cảnh rộng 2560x1920: toạ độ cảnh = toạ độ tranh x KN. */
export const KN = 20 / 9;
export type Buoi = 'chieu' | 'sang' | 'toi';
const anhLop = (buoi: Buoi, i: number) => <Img src={staticFile(`nen/${buoi}/l${i}.webp`)} style={{position: 'absolute', left: 0, top: 0, width: 1152 * KN, height: 864 * KN}} />;
/** phan 'sau': trời núi (xa) + nhà sân (mặt phẳng nhân vật). phan 'truoc': rào vườn giếng + cây bông vàng sát máy, đặt sau nhân vật. */
export const NenXua: React.FC<{buoi: Buoi; phan: 'sau' | 'truoc'; op?: number}> = ({buoi, phan, op = 1}) =>
  <div style={{position: 'absolute', inset: 0, opacity: op}}>
    {phan === 'sau' ? <><Lop p={.2} mo={.8}>{anhLop(buoi, 0)}</Lop>{anhLop(buoi, 1)}</>
      : <><Lop p={1.3} mo={1}>{anhLop(buoi, 2)}</Lop><Lop p={1.7} mo={3}>{anhLop(buoi, 3)}</Lop></>}
  </div>;
