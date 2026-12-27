// Tập 4 · Trưa hè trốn ngủ (tự sự, 2D vẽ tay): 3 clip Flow + hình tĩnh trong public/tap/tap04_quat/.
// Hai bản: Reels (giọng Trang, phụ đề, piano) và TikTok (chỉ chữ, không tiếng).
// giong.wav là bản nghe thử đã ghép sẵn khoảng nghỉ; mọi mốc giây của Reels tính theo file này.
import React from 'react';
import {AbsoluteFill, Html5Audio, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import {ip, FONT, Vignette, Watermark} from './kit';
import {NhatKy} from './Tap';
import {Tint} from './canh/chung';
import './fonts';

const fr = (s: number) => Math.round(s * 30);
const D = 'tap/tap04_quat/';
/** Khung máy: [tâm x, tâm y, độ phóng], x và y từ 0 đến 1 trong hình. */
type Khung = [number, number, number];
/** Một cú máy từ giây `a` đến `b`, đi từ khung `k0` tới `k1`. `mo`: số khung hình hòa vào. */
type Shot = {src: string; a: number; b: number; k0: Khung; k1: Khung; mo?: number};

const ME_CAN: Khung = [.72, .6, 2.3], TOAN: Khung = [.5, .5, 1];
const REELS: Shot[] = [
  {src: 'v1.mp4', a: 0, b: 5.6, k0: ME_CAN, k1: [.71, .6, 2.1]},
  {src: 'h1.jpg', a: 5.6, b: 12.8, k0: [.5, .5, 1.02], k1: [.68, .58, 1.4], mo: 18},
  {src: 'h1.jpg', a: 12.8, b: 19.2, k0: [.72, .6, 1.75], k1: [.74, .6, 1.95], mo: 12},
  {src: 'h1.jpg', a: 19.2, b: 25.3, k0: [.66, .575, 2.5], k1: [.66, .565, 2.25], mo: 15},
  {src: 'k2.jpg', a: 25.3, b: 29.2, k0: [.4, .62, 1.7], k1: [.42, .6, 1.45], mo: 15},
  {src: 'v2a.mp4', a: 29.2, b: 32.6, k0: [.42, .6, 1.45], k1: [.42, .6, 1.35]},
  {src: 'v2b.mp4', a: 32.6, b: 34.75, k0: [.6, .55, 1.12], k1: [.6, .55, 1.05], mo: 6},
  {src: 'h2.jpg', a: 34.75, b: 37, k0: [.55, .66, 1.35], k1: [.5, .55, 1.1], mo: 6},
  {src: 'h3.jpg', a: 37, b: 41.7, k0: [.5, .55, 1.05], k1: [.62, .6, 1.4], mo: 15},
  {src: 'v1.mp4', a: 41.7, b: 50, k0: [.62, .6, 1.75], k1: [.5, .56, 1.12], mo: 15},
  {src: 'h3.jpg', a: 50, b: 52.15, k0: [.55, .57, 1.3], k1: [.52, .56, 1.22], mo: 15},
  {src: 'h2.jpg', a: 52.15, b: 55.2, k0: [.5, .55, 1.15], k1: [.5, .5, 1], mo: 12},
  {src: 'ngu.jpg', a: 55.2, b: 59.55, k0: [.45, .55, 1.1], k1: [.4, .57, 1.28], mo: 24},
  {src: 'h4.jpg', a: 59.55, b: 71.4, k0: [.5, .45, 1.08], k1: [.52, .36, 1.5], mo: 18},
  {src: 'v3.mp4', a: 71.4, b: 82.4, k0: TOAN, k1: [.5, .46, 1.08], mo: 18},
];
const KET = 81.6; export const DAI_R = fr(88);

/** Phụ đề: mỗi cụm gồm các phần, hiện dần theo giọng. [giây, chữ]; '/' = xuống dòng trước phần đó. */
type Cum = {b: number; p: [number, string][]};
const PHU_DE: Cum[] = [
  {b: 5.4, p: [[-1, 'Có một người...'], [1.5, 'ngủ rồi,'], [2.65, '/mà tay vẫn còn quạt cho mình.']]},
  {b: 8.8, p: [[5.9, 'Hồi đó,'], [6.95, '/nhà chưa có quạt máy.']]},
  {b: 12.8, p: [[8.9, 'Trưa hè,'], [9.7, 'mẹ trải chiếu,'], [11.05, '/nằm giữa hai anh em.']]},
  {b: 16.5, p: [[13, 'Quạt bên này một cái,'], [14.9, '/bên kia một cái.']]},
  {b: 19.1, p: [[16.7, 'Còn lưng áo mẹ'], [17.4, '/thì ướt đẫm.']]},
  {b: 29.1, p: [[25.8, 'Mà con nít,'], [27.15, '/đâu biết thương một giấc trưa.']]},
  {b: 32.5, p: [[29.35, 'Chờ mẹ ngủ,'], [30.8, '/anh Hai khều mình.']]},
  {b: 36.8, p: [[32.7, 'Hai đứa bò ra khỏi chiếu,'], [34.95, '/chạy ào ra đồng.']]},
  {b: 40, p: [[37.2, 'Có lần,'], [38, '/mình quay về lấy cái nón.']]},
  {b: 41.7, p: [[40.25, 'Mẹ vẫn ngủ.']]},
  {b: 45.1, p: [[41.9, 'Mà tay mẹ vẫn quạt...'], [43.95, '/quạt hoài...']]},
  {b: 48, p: [[45.25, 'vào chỗ trống'], [46.0, '/mình vừa nằm.']]},
  {b: 52, p: [[50.1, 'Mình đứng nhìn một chút.']]},
  {b: 54.7, p: [[52.15, 'Rồi...'], [52.8, 'lại chạy đi chơi.']]},
  {b: 59.5, p: [[55.6, 'Gần hai mươi năm sau,'], [57.55, '/nằm trong căn phòng máy lạnh,']]},
  {b: 61.3, p: [[59.7, 'mình mới hiểu.']]},
  {b: 65.8, p: [[61.7, 'Cả ngày,'], [62.85, 'mẹ chỉ có'], [63.9, '/một giấc trưa để nghỉ.']]},
  {b: 71, p: [[66.1, 'Vậy mà giấc trưa đó,'], [68, '/mẹ cũng đem chia cho tụi mình.']]},
  {b: 75.7, p: [[72, 'Nếu bạn còn mẹ,'], [73.65, '/hôm nay gọi cho mẹ nha.']]},
  {b: 77.6, p: [[75.9, 'Hỏi một câu thôi:']]},
  {b: 81.6, p: [[77.75, '“Mẹ ơi,'], [78.9, 'trưa nay mẹ'], [79.65, '/có ngủ được không?”']]},
];

const TIKTOK: Shot[] = [
  {src: 'v1.mp4', a: 0, b: 5, k0: ME_CAN, k1: [.71, .6, 2.1]},
  {src: 'h1.jpg', a: 5, b: 10, k0: [.55, .54, 1.1], k1: [.68, .58, 1.5], mo: 15},
  {src: 'k2.jpg', a: 10, b: 11.6, k0: [.42, .6, 1.5], k1: [.42, .6, 1.45], mo: 12},
  {src: 'v2a.mp4', a: 11.6, b: 15, k0: [.42, .6, 1.45], k1: [.42, .6, 1.35]},
  {src: 'v2b.mp4', a: 15, b: 17.1, k0: [.6, .55, 1.12], k1: [.6, .55, 1.05], mo: 6},
  {src: 'h2.jpg', a: 17.1, b: 21.6, k0: [.55, .66, 1.35], k1: [.5, .52, 1.05], mo: 6},
  {src: 'h3.jpg', a: 21.6, b: 26.4, k0: [.5, .55, 1.05], k1: [.62, .6, 1.4], mo: 15},
  {src: 'v1.mp4', a: 26.4, b: 34, k0: [.62, .6, 1.75], k1: [.5, .56, 1.12], mo: 15},
  {src: 'h4.jpg', a: 34, b: 44, k0: [.5, .45, 1.08], k1: [.52, .38, 1.4], mo: 24},
  {src: 'v3.mp4', a: 44, b: 51.8, k0: TOAN, k1: [.5, .48, 1.04], mo: 18},
];
const KET_T = 50.8; export const DAI_T = fr(54.5);
/** Chữ bản TikTok: câu chiêm nghiệm tự viết (không trích của ai), mỗi câu khớp với hình đang chiếu. */
const CHU_T: Cum[] = [
  {b: 4.8, p: [[-1, 'Người thương bạn nhất'], [-1, '/thường chẳng nói lời thương.']]},
  {b: 9.8, p: [[5.4, 'Hạnh phúc từng rất nhỏ:'], [6.4, '/một manh chiếu, có mẹ nằm bên.']]},
  {b: 16.9, p: [[10.7, 'Khi còn bé,'], [11.7, '/ta chỉ mong trốn đi thật xa.']]},
  {b: 21.4, p: [[17.4, 'Lớn rồi mới biết, xa nhất'], [18.4, '/là đường về lại tuổi thơ.']]},
  {b: 26.2, p: [[22, 'Ta mải chạy về phía trước,'], [23, '/quên người ở lại phía sau.']]},
  {b: 33.8, p: [[27, 'Tình thương của mẹ là vậy:'], [28.4, '/ta đi rồi, tay vẫn chưa ngừng.']]},
  {b: 39, p: [[34.8, 'Có những điều phải đủ lớn,'], [35.8, '/đủ xa, mới kịp hiểu ra.']]},
  {b: 43.8, p: [[39.3, 'Chỉ sợ ngày mình hiểu được,'], [40.3, '/tóc mẹ đã bạc mất rồi.']]},
  {b: 50.7, p: [[44.8, 'Thương ai, đừng để dành.'], [46.2, '/Hôm nay, gọi cho mẹ nha.']]},
];

const Quay: React.FC<{s: Shot}> = ({s}) => {
  const f = useCurrentFrame(), n = fr(s.b - s.a);
  const g = (i: 0 | 1 | 2) => interpolate(f, [0, n], [s.k0[i], s.k1[i]], {easing: Easing.inOut(Easing.sin), extrapolateRight: 'clamp'});
  const z = g(2), kep = (c: number) => Math.min(1 - .5 / z, Math.max(.5 / z, c));   // không để lộ mép hình
  const st: React.CSSProperties = {position: 'absolute', width: '100%', height: '100%', objectFit: 'cover'};
  return <AbsoluteFill style={{overflow: 'hidden', background: '#000', opacity: s.mo ? ip(f, [0, s.mo], [0, 1]) : 1}}>
    <AbsoluteFill style={{transformOrigin: '0 0', transform: `translate(${(.5 - kep(g(0)) * z) * 1080}px, ${(.5 - kep(g(1)) * z) * 1920}px) scale(${z})`}}>
      {s.src.endsWith('.mp4')
        ? <OffthreadVideo src={staticFile(D + s.src)} muted style={st} />
        : <Img src={staticFile(D + s.src)} style={st} />}
    </AbsoluteFill>
  </AbsoluteFill>;
};

/** Các cú máy nối nhau; cú trước nằm lại phía dưới tới khi cú sau hòa vào xong, không lộ nền đen. */
const Phim: React.FC<{ds: Shot[]; het: number}> = ({ds, het}) => <>
  {ds.map((s, i) => {
    const giu = i === ds.length - 1 ? fr(het - s.b) : ds[i + 1].mo ?? 0;
    return <Sequence key={i} from={fr(s.a)} durationInFrames={fr(s.b) - fr(s.a) + giu}><Quay s={s} /></Sequence>;
  })}
</>;

const BONG = '0 2px 4px rgba(25,14,8,.95), 0 0 16px rgba(25,14,8,.9), 0 0 40px rgba(25,14,8,.7)';
const NEN: React.CSSProperties = {position: 'absolute', inset: '-80px -120px', background: 'radial-gradient(ellipse 50% 50% at 50% 50%, rgba(22,13,7,.66) 0%, rgba(22,13,7,.45) 55%, rgba(22,13,7,0) 100%)'};
const Chu: React.FC<{ds: Cum[]; co: number; trich?: boolean}> = ({ds, co, trich}) => {
  const t = useCurrentFrame() / 30, c = ds.find(c => t >= c.p[0][0] && t < c.b);
  if (!c) return null;
  return <div style={{position: 'absolute', left: 90, right: 90, top: 1300, height: 190, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: ip(t, [c.b - .25, c.b], [1, 0])}}>
    <div style={{position: 'relative', textAlign: 'center', fontFamily: trich ? FONT.trich : FONT.tieuDe, fontWeight: trich ? 600 : 700, fontSize: co, lineHeight: 1.32, color: '#FFF8E8', textShadow: BONG, whiteSpace: 'nowrap'}}>
      <div style={{...NEN, opacity: ip(t, [c.p[0][0], c.p[0][0] + .4], [0, 1])}} />
      {c.p.map(([s, w], i) => <React.Fragment key={i}>{w[0] === '/' && <br />}
        <span style={{position: 'relative', opacity: ip(t, [s, s + .35], [0, 1])}}>{w.replace('/', '')}{' '}</span></React.Fragment>)}
    </div>
  </div>;
};

/** Hai câu thơ của Trần Quốc Minh, hiện theo giọng đọc. */
const Tho: React.FC = () => {
  const t = useCurrentFrame() / 30; if (t < 19.5 || t > 25.3) return null;
  const v = (s: number) => ip(t, [s, s + .6], [0, 1]);
  return <div style={{position: 'absolute', left: 60, right: 60, top: 1325, textAlign: 'center', textShadow: BONG, opacity: ip(t, [24.9, 25.3], [1, 0])}}>
    <div style={{...NEN, opacity: v(19.5)}} />
    <div style={{position: 'relative', fontFamily: FONT.trich, fontWeight: 500, fontSize: 62, lineHeight: 1.4, color: '#FFF3D6'}}>
      <div style={{opacity: v(19.7)}}>“Lời ru có gió mùa thu</div>
      <div style={{opacity: v(22.1)}}>Bàn tay mẹ quạt mẹ đưa gió về.”</div>
    </div>
    <div style={{position: 'relative', marginTop: 10, fontFamily: FONT.tieuDe, fontWeight: 700, fontSize: 38, color: '#FFDF9A', opacity: v(22.6)}}>Trần Quốc Minh · Mẹ</div>
  </div>;
};

const Ket: React.FC<{tu: number; hoi: [string, string]}> = ({tu, hoi}) => {
  const t = useCurrentFrame() / 30 - tu; if (t < 0) return null;
  const v = (s: number) => ip(t, [s, s + .6], [0, 1]);
  return <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', paddingBottom: 200}}>
    <Img src={staticFile('logo.png')} style={{width: 420, height: 420, borderRadius: '50%', opacity: v(.2), transform: `scale(${.94 + .06 * v(.2)})`}} />
    <div style={{marginTop: 56, background: 'rgba(255,243,214,.95)', borderRadius: 36, padding: '40px 56px', textAlign: 'center', boxShadow: '0 20px 60px rgba(0,0,0,.4)', opacity: v(.6), transform: `translateY(${(1 - v(.6)) * 20}px)`}}>
      <div style={{fontFamily: FONT.tieuDe, fontWeight: 800, fontSize: 64, lineHeight: 1.25, color: '#7A3B22'}}>{hoi[0]}<br />{hoi[1]}</div>
    </div>
  </AbsoluteFill>;
};

const BanDung: React.FC<{ds: Shot[]; chu: Cum[]; ket: number; dai: number; loe: [number, number]; trich?: boolean; hoi?: [string, string]; children?: React.ReactNode}> = ({ds, chu, ket, dai, loe, trich, hoi = ['Hồi nhỏ, bạn trốn', 'ngủ trưa đi đâu?'], children}) => {
  const t = useCurrentFrame() / 30, k = ip(t, [ket, ket + .8], [0, 1]), het = dai / 30;
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{filter: k ? `blur(${k * 14}px) brightness(${1 - .4 * k})` : undefined, transform: k ? `scale(${1 + .05 * k})` : undefined}}><Phim ds={ds} het={het} /></AbsoluteFill>
    {/* chớp nắng: rời hiện tại vào ký ức, và từ ký ức về hiện tại */}
    {loe.map(s => <Tint key={s} color="#FFF0CF" op={ip(t, [s - .4, s + .15, s + 1], [0, .42, 0])} />)}
    <NhatKy /><Vignette op={.28} /><Watermark />
    <Chu ds={chu} co={62} trich={trich} />
    {children}
    <Ket tu={ket + .3} hoi={hoi} />
    <AbsoluteFill style={{background: '#000', opacity: ip(t, [het - .7, het], [0, 1])}} />
  </AbsoluteFill>;
};

/** Các đoạn đang có lời, để nhạc lùi xuống. */
const NOI: [number, number][] = [[5.9, 12.5], [13, 18.7], [19.7, 24.5], [25.8, 28.95], [29.3, 32], [32.7, 36.1], [37.2, 41.3], [50.1, 54], [55.6, 60.7], [61.7, 65.3], [66.1, 69.9], [72, 77.2], [77.8, 80.8]];
const NHAC = .37, QUAT = .35;
/** Nhạc thấp hơn giọng khoảng 12 dB, nhỉnh lên ở chỗ nghỉ. */
const nenNhac = (s: number) => {
  const xa = Math.min(...NOI.map(([a, b]) => s < a ? a - s : s > b ? s - b : 0));
  return NHAC * (1 + .5 * ip(xa, [.15, .9], [0, 1]));
};

export const Tap4Reels: React.FC = () =>
  <BanDung ds={REELS} chu={PHU_DE} ket={KET} dai={DAI_R} loe={[5.6, 55.2]}>
    <Tho />
    <Html5Audio src={staticFile(D + 'giong.wav')} />
    {/* Bài hát ru của Brahms: lượt đầu cho tuổi thơ, lượt sau cho hiện tại; nhạc tắt dần rồi lặng hẳn lúc mẹ quạt vào chỗ trống (43,4 đến 50,3 giây) */}
    <Sequence from={fr(5.2)} durationInFrames={fr(38.3)}><Html5Audio src={staticFile(D + 'nhac_me.wav')} trimBefore={fr(1.9)} volume={f => nenNhac(f / 30 + 5.2) * ip(f / 30, [0, 1, 34.8, 38.2], [0, 1, 1, 0])} /></Sequence>
    <Sequence from={fr(50.3)}><Html5Audio src={staticFile(D + 'nhac_me.wav')} trimBefore={fr(48.3)} volume={f => nenNhac(f / 30 + 50.3) * ip(f / 30, [0, 1.5, 34.2, 37.6], [0, 1, 1, 0])} /></Sequence>
    <Sequence durationInFrames={fr(6)}><Html5Audio src={staticFile(D + 'quat.wav')} volume={f => QUAT * ip(f / 30, [0, .3, 5, 6], [0, 1, 1, 0])} /></Sequence>
    <Sequence from={fr(41.7)} durationInFrames={fr(8.8)}><Html5Audio src={staticFile(D + 'quat.wav')} volume={f => QUAT * ip(f / 30, [0, .5, 5.2, 5.8, 7.9, 8.8], [0, 1, 1, 1.6, 1.6, 0])} /></Sequence>
  </BanDung>;

export const Tap4TikTok: React.FC = () => <BanDung ds={TIKTOK} chu={CHU_T} ket={KET_T} dai={DAI_T} loe={[5, 34]} trich hoi={['Hôm nay, bạn đã', 'gọi cho mẹ chưa?']} />;
