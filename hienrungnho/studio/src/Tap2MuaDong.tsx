// Tập 2 · Nỗi nhớ mùa đông: 5 clip Flow trong public/tap/tap02_mua_dong/canh1..5.mp4
// Bài hát: đặt file (có quyền dùng) vào cùng thư mục, truyền props {"nhac":"bai_hat.wav","tuGiay":<giây bắt đầu điệp khúc>}.
// Không có file: {"nhac":null} = bản chừa chỗ để thêm nhạc trong ứng dụng.
import React from 'react';
import {AbsoluteFill, Html5Audio, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate} from 'remotion';
import {ip, EIO, FONT, Vignette, Watermark} from './kit';
import {NhatKy} from './Tap';
import {Tint} from './canh/chung';
import {PhimXua} from './canh/khong-gian';
import './fonts';

const fr = (s: number) => Math.round(s * 30);
const D = 'tap/tap02_mua_dong/';
type Shot = {clip: number; tu: number; toc: number; at: number; dai: number; z: [number, number]; tam: string; xua?: boolean; mo: number};
const CANH: Shot[] = [
  {clip: 1, tu: 0, toc: .9, at: 0, dai: 8.8, z: [1, 1.08], tam: '35% 45%', mo: 0},
  {clip: 2, tu: 0, toc: .9, at: 8.4, dai: 8.8, z: [1.02, 1.12], tam: '30% 45%', mo: 12},
  {clip: 3, tu: 0, toc: .85, at: 16.8, dai: 9.3, z: [1.1, 1.02], tam: '35% 60%', xua: true, mo: 18},
  {clip: 4, tu: 0, toc: .8, at: 25.7, dai: 9.9, z: [1, 1.1], tam: '40% 55%', xua: true, mo: 14},
  {clip: 5, tu: 0, toc: 1, at: 35.2, dai: 3.05, z: [1.02, 1.04], tam: '45% 45%', mo: 12},
  {clip: 5, tu: 3, toc: .7, at: 38.2, dai: 3.35, z: [1.04, 1.1], tam: '35% 35%', mo: 0},
  {clip: 5, tu: 5.25, toc: .43, at: 41.5, dai: 6.3, z: [1, 1], tam: '45% 40%', mo: 6},
];
const KET = 47.8; export const DAI_MD = fr(67.5);
/** Giọng Trang: câu nào bắt đầu ở giây nào, dài bao nhiêu (public/tap/tap02_mua_dong/cau<n>.wav, tạo bằng cong-cu/doc_trang.py). */
export const LOI: {at: number; dai: number}[] = [
  {at: 1.2, dai: 6.16}, {at: 9.3, dai: 5.43}, {at: 18.4, dai: 5.07}, {at: 26.8, dai: 6.14}, {at: 36.9, dai: 4.19}, {at: 41.4, dai: 6.87}, {at: 48.9, dai: 5.69}, {at: 56.2, dai: 3.83}, {at: 60.5, dai: 4.64}];
const CHUONG = 35.6;

const Quay: React.FC<{s: Shot}> = ({s}) => {
  const f = useCurrentFrame();
  const z = interpolate(f, [0, fr(s.dai)], s.z, {easing: EIO, extrapolateRight: 'clamp'});
  const b = <AbsoluteFill style={{overflow: 'hidden', background: '#000'}}><AbsoluteFill style={{transform: `scale(${z})`, transformOrigin: s.tam}}>
    <OffthreadVideo src={staticFile(`${D}canh${s.clip}.mp4`)} muted trimBefore={fr(s.tu)} playbackRate={s.toc} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
  </AbsoluteFill></AbsoluteFill>;
  return <AbsoluteFill style={{opacity: s.mo ? ip(f, [0, s.mo], [0, 1]) : 1}}>{s.xua ? <PhimXua muc={.3}>{b}</PhimXua> : b}</AbsoluteFill>;
};

const BONG = '0 2px 5px rgba(25,14,8,.95), 0 0 22px rgba(25,14,8,.85), 0 0 50px rgba(25,14,8,.6)';
/** Chữ hiện từ giây a tới giây b, đặt ở độ cao y. */
const Chu: React.FC<{a: number; b: number; y: number; dong: string[]; nguon?: string; co?: number; mau?: string; nghieng?: boolean}> = ({a, b, y, dong, nguon, co = 58, mau = '#FFF6E5', nghieng = true}) => {
  const t = useCurrentFrame() / 30;
  if (t < a || t > b) return null;
  const op = ip(t, [b - .5, b], [1, 0]);
  return <div style={{position: 'absolute', left: 60, right: 60, top: y, textAlign: 'center', opacity: op, textShadow: BONG}}>
    <div style={{position: 'absolute', inset: '-70px -60px', background: 'radial-gradient(ellipse 50% 50% at 50% 50%, rgba(22,13,7,.62) 0%, rgba(22,13,7,.4) 55%, rgba(22,13,7,0) 100%)', opacity: ip(t, [a, a + .7], [0, 1])}} />
    {dong.map((d, i) => { const v = ip(t, [a + i * .55, a + i * .55 + .7], [0, 1]);
      return <div key={i} style={{fontFamily: nghieng ? FONT.trich : FONT.tieuDe, fontWeight: nghieng ? 500 : 800, fontSize: co, lineHeight: 1.38, color: mau, position: 'relative', opacity: v, transform: `translateY(${(1 - v) * 16}px)`}}>{d}</div>; })}
    {nguon && <div style={{position: 'relative', marginTop: 12, fontFamily: FONT.tieuDe, fontWeight: 700, fontSize: 36, color: '#FFDF9A', opacity: ip(t, [a + dong.length * .55, a + dong.length * .55 + .7], [0, 1])}}>{nguon}</div>}
  </div>;
};

export const Tap2MuaDong: React.FC<{nhac: string | null; tuGiay: number}> = ({nhac, tuGiay}) => {
  const f = useCurrentFrame(), t = f / 30, k = ip(t, [KET, KET + .8], [0, 1]);
  const vol = (x: number) => {   // nhạc lùi khi có lời đọc, nổi lại giữa các câu
    const s = x / 30, xa = Math.min(...LOI.map(l => s < l.at ? l.at - s : s > l.at + l.dai ? s - l.at - l.dai : 0));
    return (.42 + .5 * ip(xa, [.1, .9], [0, 1])) * ip(s, [0, .4, 63.5, 67.5], [.6, 1, 1, 0]);
  };
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{filter: k ? `blur(${k * 12}px) brightness(${1 - .5 * k})` : undefined}}>
      {CANH.map((s, i) => <Sequence key={i} from={fr(s.at)} durationInFrames={i === CANH.length - 1 ? fr(KET + 1 - s.at) : fr(s.dai)}><Quay s={s} /></Sequence>)}
      {t >= KET && <Img src={staticFile(`${D}khung_cuoi.png`)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover'}} />}
    </AbsoluteFill>
    <Tint color="#FFF0CF" op={ip(t, [16.3, 17.1, 18.1], [0, .8, 0])} />
    <Tint color="#EAF4FF" op={ip(t, [35.0, 35.35, 35.9], [0, .55, 0])} />
    <NhatKy /><Vignette op={.3} /><Watermark />
    {/* câu mở đầu hiện đủ ngay từ khung hình đầu tiên */}
    <Chu a={-3} b={8.2} y={190} co={60} dong={['“Cuộc đời chỉ có thể hiểu được', 'khi nhìn về phía sau,', 'nhưng phải sống về phía trước.”']} nguon="Søren Kierkegaard · Nhật ký, 1843" />
    <Chu a={9} b={16.5} y={190} co={58} dong={['“Giữa mùa đông,', 'tôi nhận ra trong tôi có', 'một mùa hè không gì khuất phục.”']} nguon="Albert Camus · Trở lại Tipasa" />
    <Chu a={18.2} b={25.4} y={1400} co={54} dong={['“Ôi tuổi thơ hạnh phúc,', 'quãng đời không bao giờ', 'trở lại được nữa!”']} nguon="Lev Tolstoy · Thời thơ ấu" />
    <Chu a={26.4} b={34.9} y={1400} co={54} dong={['“Người ta chỉ thấy rõ bằng trái tim.', 'Điều cốt yếu,', 'mắt thường không nhìn thấy.”']} nguon="Saint-Exupéry · Hoàng tử bé" />
    <Chu a={36.8} b={41.3} y={1330} co={60} nghieng={false} mau="#FFD36E" dong={['Lạnh thế này,', 'chỉ muốn cuộn mình', 'trong mền mãi thôi...']} />
    <Chu a={41.3} b={48.3} y={1330} co={60} nghieng={false} mau="#FFD36E" dong={['Nhưng thôi, dậy nào!', 'Cất nỗi nhớ vào tim,', 'đi làm thôi, hết lười rồi nha!']} />
    <Chu a={KET + .6} b={55.8} y={680} co={62} dong={['“Cuộc đời không phải là', 'những gì ta đã sống,', 'mà là những gì ta còn nhớ...”']} nguon="Gabriel García Márquez · Sống để kể lại" />
    {t > 55.8 && <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', padding: 80, opacity: ip(t, [55.8, 56.5], [0, 1])}}>
      <div style={{fontFamily: FONT.trich, fontSize: 64, lineHeight: 1.35, color: '#FFF3D6', textAlign: 'center', textShadow: BONG}}>Nhớ hôm qua một chút,<br />rồi cố gắng cho hôm nay.</div>
      <div style={{marginTop: 70, background: 'rgba(255,243,214,.95)', borderRadius: 36, padding: '40px 52px', textAlign: 'center', boxShadow: '0 20px 60px rgba(0,0,0,.45)'}}>
        <div style={{fontFamily: FONT.tieuDe, fontWeight: 800, fontSize: 58, lineHeight: 1.25, color: '#7A3B22'}}>Trời lạnh, điều gì kéo bạn<br />ra khỏi mền mỗi sáng?</div>
        <div style={{marginTop: 14, fontFamily: FONT.tieuDe, fontWeight: 700, fontSize: 36, color: '#A5533C'}}>Kể Hiên Rừng Nhỏ nghe với nha</div>
      </div></AbsoluteFill>}
    <AbsoluteFill style={{background: '#000', opacity: ip(t, [66.4, 67.5], [0, 1])}} />
    {/* không dùng tiếng gốc của clip (có tiếng hú): chỉ piano và giọng Trang */}
    {LOI.map((l, n) => <Sequence key={n} from={fr(l.at)} durationInFrames={fr(l.dai + .4)}><Html5Audio src={staticFile(`${D}cau${n}.wav`)} /></Sequence>)}
    {nhac && <Html5Audio src={staticFile(D + nhac)} trimBefore={fr(tuGiay)} volume={vol} />}
  </AbsoluteFill>;
};
