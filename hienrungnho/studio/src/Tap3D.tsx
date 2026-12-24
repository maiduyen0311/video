// Tập 1 · Về ngồi trước hiên, bản 3D: CHỈ dùng 4 clip 3D (public/tap/tap01_3d/canh1..4.mp4).
// Lời: kich-ban/tap01-3d.json → giọng tap/tap01_3d/giong.wav (tao_giong.py). Mỗi câu đặt ở giây nào: CAU. Cú máy nào cắt từ clip nào: CANH.
// Nhạc + mưa + lật sách: python cong-cu/tao_nhac_3d.py studio/public/tap/tap01_3d 76
import React from 'react';
import {AbsoluteFill, Html5Audio, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate, random} from 'remotion';
import {ip, EIO, FONT, Vignette, Watermark} from './kit';
import {Timeline, Line} from './types';
import {PhuDe, NhatKy} from './Tap';
import {Tint} from './canh/chung';
import {PhimXua} from './canh/khong-gian';
import './fonts';

const FPS = 30;
const fr = (s: number) => Math.round(s * FPS);

/** Một cú máy: clip nào, bắt đầu ở giây `tu` của clip, tốc độ `toc`, đặt ở giây `at` của video, dài `dai` giây.
 *  cam: [tiến độ 0..1, tâm x 0..1, tâm y 0..1, độ phóng]. xua: màu phim cũ. mua: mưa ngoài cửa sổ. */
type Shot = {clip: number; tu: number; toc: number; at: number; dai: number; cam: [number, number, number, number][]; xua?: boolean; mua?: boolean; mo?: number};
const CANH: Shot[] = [
  // 1. Xu đọc sách, ngoài trời mưa: toàn → cận trang sách + tấm hình → cận mặt
  {clip: 1, tu: 0, toc: .85, at: 0, dai: 7.6, cam: [[0, .5, .45, 1.0], [1, .5, .45, 1.08]], mua: true},
  {clip: 1, tu: .5, toc: .85, at: 7.5, dai: 5.6, cam: [[0, .7, .9, 1.65], [1, .68, .9, 1.75]], mua: true, mo: 9},
  {clip: 1, tu: 2.8, toc: .9, at: 13.0, dai: 5.7, cam: [[0, .5, .4, 1.4], [1, .5, .4, 1.5]], mua: true, mo: 9},
  // 2. Xu cầm tấm hình lên: toàn → cận tấm hình và nụ cười
  {clip: 2, tu: 0, toc: .9, at: 18.3, dai: 5.0, cam: [[0, .5, .5, 1.0], [1, .5, .45, 1.06]], mua: true},
  {clip: 2, tu: 3.6, toc: .82, at: 23.2, dai: 5.4, cam: [[0, .55, .38, 1.3], [.85, .62, .4, 1.4], [1, .7, .42, 1.6]], mua: true, mo: 9},
  // 3. Sân nhà xưa: toàn cảnh → cận ba → cận mẹ → hai anh em → hai anh em cười
  {clip: 3, tu: 0, toc: .85, at: 28.2, dai: 5.3, cam: [[0, .5, .45, 1.05], [1, .5, .45, 1.0]], xua: true},
  {clip: 3, tu: 1, toc: .86, at: 33.5, dai: 3.6, cam: [[0, .55, .42, 1.7], [1, .54, .42, 1.8]], xua: true, mo: 9},
  {clip: 3, tu: 2.5, toc: .87, at: 37.0, dai: 3.9, cam: [[0, .12, .5, 1.75], [1, .1, .5, 1.85]], xua: true, mo: 9},
  {clip: 3, tu: 3, toc: .86, at: 40.8, dai: 5.0, cam: [[0, .5, .75, 1.3], [1, .5, .65, 1.1]], xua: true, mo: 9},
  {clip: 3, tu: .4, toc: .84, at: 45.7, dai: 4.3, cam: [[0, .5, .72, 1.6], [1, .5, .7, 1.5]], xua: true, mo: 9},
  // 4. Ban công: toàn → cận bàn trà → bật cười → ngắm trăng → cận hai gương mặt
  {clip: 4, tu: 1.5, toc: .875, at: 49.6, dai: 4.0, cam: [[0, .5, .55, 1.1], [1, .5, .5, 1.02]], mo: 18},
  {clip: 4, tu: 2, toc: .85, at: 53.5, dai: 2.8, cam: [[0, .42, .6, 1.6], [1, .42, .58, 1.7]], mo: 9},
  {clip: 4, tu: 0, toc: .82, at: 56.2, dai: 3.8, cam: [[0, .5, .38, 1.45], [1, .5, .38, 1.55]], mo: 9},
  {clip: 4, tu: 4.6, toc: .87, at: 59.9, dai: 3.0, cam: [[0, .5, .45, 1.25], [1, .5, .5, 1.05]], mo: 9},
  {clip: 4, tu: 5.4, toc: .84, at: 62.8, dai: 3.0, cam: [[0, .5, .3, 1.45], [1, .5, .3, 1.55]], mo: 9},
  // màn hình kết: clip 4 gần như đứng yên, mờ và tối dưới chữ
  {clip: 4, tu: 7.0, toc: .1, at: 65.6, dai: 9.4, cam: [[0, .5, .5, 1.0], [1, .5, .5, 1.06]], mo: 15},
];
export const DAI_3D = fr(75);
const KET = fr(65.6);

/** Câu nào đặt ở giây nào (tìm trong timeline theo mấy chữ đầu). */
const CAU: {tim: string; at: number}[] = [
  {tim: 'Tất cả người lớn', at: 1.0},             // trích Saint-Exupéry, tên tác giả hiện dưới video
  {tim: 'Hóa ra, nơi khó', at: 8.3},
  {tim: 'mà là một buổi chiều', at: 13.45},
  {tim: 'Cầm tấm hình cũ', at: 18.9},
  {tim: 'Hóa ra ngày đó', at: 22.95},
  {tim: 'Khoảng sân đất', at: 28.8},
  {tim: 'Ba thong thả', at: 33.7},
  {tim: 'Mẹ lặng lẽ', at: 37.1},
  {tim: 'Giữa khung trời', at: 41.0},
  {tim: 'vô tư', at: 45.8},
  {tim: 'Không có hiên', at: 50.2},
  {tim: 'Tối nay bạn thử', at: 56.35},
  {tim: 'Tuổi thơ đâu có mất', at: 60.6},
  {tim: 'Nó vẫn ngồi đó', at: 62.3},
  {tim: 'Chúc bạn luôn', at: 66.3},
  {tim: 'Ký ức tuổi thơ', at: 70.8},
];
const LAT_SACH = 17.7;   // tiếng lật trang trước khi vào cảnh 2

/** Mưa ngoài cửa sổ phòng Xu (cảnh 1, 2): vệt mưa rơi sau kính + giọt nước đọng, trượt xuống trên kính.
 *  Chỉ vẽ trong phần kính không bị đầu Xu che (toạ độ khung 1080x1920 của clip). */
const KINH_VUNG = 'M368,0 H742 V372 H586 V286 H368 Z';
const MuaCua: React.FC<{op?: number}> = ({op = 1}) => {
  const f = useCurrentFrame();
  return <svg width={1080} height={1920} style={{position: 'absolute', inset: 0, opacity: op}}>
    <defs><clipPath id="kinh"><path d={KINH_VUNG} /></clipPath>
      <linearGradient id="vet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#fff" stopOpacity="0" /><stop offset="1" stopColor="#F4F8FF" stopOpacity=".9" /></linearGradient></defs>
    <g clipPath="url(#kinh)">
      {/* trời mưa xám hơn chút */}
      <rect x={360} y={0} width={400} height={380} fill="#5E6E85" opacity={.16} />
      {/* vệt mưa rơi (2 lớp xa/gần) */}
      {Array.from({length: 130}).map((_, k) => {
        const gan = k % 3 === 0, v = gan ? 34 : 24, dai = gan ? 46 : 30;
        const x0 = 340 + random('mx' + k) * 440, y = ((random('my' + k) * 460 + f * v) % 460) - 60;
        const x = x0 + y * .12;
        return <line key={k} x1={x} y1={y} x2={x + dai * .12} y2={y + dai} stroke="url(#vet)" strokeWidth={gan ? 2.2 : 1.4} opacity={gan ? .75 : .5} />;
      })}
      {/* giọt nước đọng trên kính, vài giọt chậm rãi trượt xuống */}
      {Array.from({length: 34}).map((_, k) => {
        const r = 2.5 + random('gr' + k) * 5, x = 372 + random('gx' + k) * 366;
        const truot = random('gt' + k) < .3, y0 = random('gy' + k) * 380;
        const y = truot ? (y0 + Math.max(0, f - random('gd' + k) * 120) * (1.2 + random('gv' + k) * 2.2)) % 400 : y0;
        return <g key={k}>
          {truot && <line x1={x} y1={Math.max(0, y - 60)} x2={x} y2={y} stroke="#EAF2FF" strokeWidth={r * .5} opacity={.18} strokeLinecap="round" />}
          <ellipse cx={x} cy={y} rx={r} ry={r * 1.15} fill="#DDE8F5" opacity={.32} />
          <ellipse cx={x - r * .3} cy={y - r * .35} rx={r * .32} ry={r * .32} fill="#fff" opacity={.75} />
        </g>;
      })}
    </g>
  </svg>;
};

const Quay: React.FC<{sh: Shot}> = ({sh}) => {
  const f = useCurrentFrame(); const n = fr(sh.dai);
  const g = (k: number) => interpolate(f, sh.cam.map(c => c[0] * n), sh.cam.map(c => c[k]), {easing: EIO, extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const lui = Math.round(sh.tu / sh.toc * FPS);   // video bắt đầu từ giây `tu` của clip
  const body = <AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
    <AbsoluteFill style={{transform: `scale(${g(3)})`, transformOrigin: `${g(1) * 100}% ${g(2) * 100}%`}}>
      <Sequence from={-lui} layout="none">
        <OffthreadVideo src={staticFile(`tap/tap01_3d/canh${sh.clip}.mp4`)} muted playbackRate={sh.toc} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </Sequence>
      {sh.mua && <MuaCua op={sh.clip === 1 ? 1 : .8} />}
    </AbsoluteFill>
  </AbsoluteFill>;
  return <AbsoluteFill style={{opacity: sh.mo ? ip(f, [0, sh.mo], [0, 1]) : sh.at ? ip(f, [0, 12], [0, 1]) : 1}}>
    {sh.xua ? <PhimXua muc={0.55}>{body}</PhimXua> : body}
  </AbsoluteFill>;
};

/** Màn hình kết: lời chúc + câu hỏi trên nền ban công mờ. */
const ManKet: React.FC<{chuc: Line; hoi: Line}> = ({chuc, hoi}) => {
  const f = useCurrentFrame();
  const vao = (s: number) => ip(f, [s - 6, s + 14], [0, 1]);
  return <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', padding: 90}}>
    <div style={{textAlign: 'center', transform: `translateY(${(1 - vao(chuc.s)) * 24}px)`, opacity: vao(chuc.s)}}>
      <div style={{fontFamily: FONT.trich, fontSize: 76, lineHeight: 1.35, color: '#FFF3D6', textShadow: '0 4px 18px rgba(0,0,0,.7)'}}>
        Chúc bạn luôn giữ được<br />một hiên nhà bình yên<br />trong tim.</div>
    </div>
    <div style={{marginTop: 90, textAlign: 'center', transform: `scale(${.9 + .1 * vao(hoi.s)})`, opacity: vao(hoi.s),
      background: 'rgba(255,243,214,.94)', borderRadius: 36, padding: '42px 56px', boxShadow: '0 20px 60px rgba(0,0,0,.45)'}}>
      <div style={{fontFamily: FONT.tieuDe, fontWeight: 800, fontSize: 64, lineHeight: 1.25, color: '#7A3B22'}}>Ký ức tuổi thơ đẹp nhất<br />của bạn là gì?</div>
      <div style={{marginTop: 18, fontFamily: FONT.tieuDe, fontWeight: 700, fontSize: 38, color: '#A5533C'}}>Kể Hiên Rừng Nhỏ nghe dưới bình luận nha</div>
    </div>
  </AbsoluteFill>;
};

export const Tap3D: React.FC<{tl: Timeline | null}> = ({tl}) => {
  const f = useCurrentFrame();
  if (!tl) return null;
  const all = tl.scenes.flatMap(sc => sc.lines);
  const cau = CAU.map(c => {
    const l = all.find(x => x.text.startsWith(c.tim));
    if (!l) throw new Error('Không thấy câu: ' + c.tim);
    return {l, d: c.at - l.start};
  });
  const lines: Line[] = cau.map(({l, d}) => ({text: l.text, s: fr(l.start + d), e: fr(l.end + d), words: l.words.map(w => ({w: w.w, s: fr(w.s + d), e: fr(w.e + d)}))}));
  const caps = lines.filter(l => l.s < KET);
  const noi = lines.map(l => [l.s, l.e] as const);
  const nhacVol = (k: number) => {
    const xa = Math.min(...noi.map(([a, b]) => k < a ? a - k : k > b ? k - b : 0));
    const m = Math.min(1, Math.max(0, (xa - 4) / 18));
    return (0.32 + 0.3 * m * m * (3 - 2 * m)) * ip(k, [DAI_3D - 45, DAI_3D], [1, 0]);
  };
  const ket = ip(f, [KET, KET + 20], [0, 1]);
  const quaKhu = fr(28.2);
  return <AbsoluteFill style={{background: '#000'}}>
    {CANH.map((sh, i) => <Sequence key={i} from={fr(sh.at)} durationInFrames={fr(sh.dai)}>
      <AbsoluteFill style={i === CANH.length - 1 ? {filter: `blur(${10 * ket}px) brightness(${1 - .45 * ket})`} : undefined}><Quay sh={sh} /></AbsoluteFill>
    </Sequence>)}
    {/* chớp sáng ấm khi chuyển vào ký ức (cảnh 2 → 3) */}
    <Tint color="#FFF0CF" op={ip(f, [quaKhu - 14, quaKhu + 6, quaKhu + 30], [0, .85, 0])} />
    <NhatKy />
    <Vignette op={0.3} />
    <Watermark />
    <PhuDe lines={caps} em />
    {/* tên tác giả câu trích mở đầu, dưới video */}
    <div style={{position: 'absolute', left: 0, right: 0, top: 1370, textAlign: 'center', fontFamily: FONT.tieuDe, fontWeight: 700, fontSize: 44, color: '#FFE3A3',
      textShadow: '0 2px 4px rgba(30,15,10,.9), 0 3px 14px rgba(30,15,10,.9)', opacity: ip(f, [lines[0].s + 10, lines[0].s + 30, lines[0].e + 10, lines[0].e + 24], [0, 1, 1, 0])}}>
      — Saint-Exupéry · Hoàng tử bé —</div>
    <Sequence from={KET}><ManKet chuc={{...lines[lines.length - 2], s: lines[lines.length - 2].s - KET}} hoi={{...lines[lines.length - 1], s: lines[lines.length - 1].s - KET}} /></Sequence>
    <AbsoluteFill style={{background: '#000', opacity: ip(f, [DAI_3D - 24, DAI_3D], [0, 1])}} />
    {/* tiếng: lật sách, nhạc nền, giọng đọc (không dùng tiếng mưa) */}
    <Sequence from={fr(LAT_SACH)}><Html5Audio src={staticFile('tap/tap01_3d/lat_sach.wav')} volume={0.5} /></Sequence>
    <Html5Audio src={staticFile('tap/tap01_3d/nhac.wav')} volume={nhacVol} />
    {cau.map(({l, d}, k) => <Sequence key={k} from={fr(l.start + d - 0.1)} durationInFrames={fr(l.end - l.start + 0.3)}>
      <Html5Audio src={staticFile(`tap/${tl.id}/giong.wav`)} trimBefore={fr(l.start - 0.1)} trimAfter={fr(l.end + 0.2)} />
    </Sequence>)}
  </AbsoluteFill>;
};
