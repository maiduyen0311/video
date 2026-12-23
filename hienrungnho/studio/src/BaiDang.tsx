// Ảnh đăng kèm bài Facebook: 1080×1350 (4:5).
import React from 'react';
import {AbsoluteFill, Freeze, Img, staticFile} from 'remotion';
import {Sky, Stars, Moon, Glow, DenDau, Chong, Palm, Char, Cloud, Fireflies, QuatMo, FONT, MAU, outline, LaCay, Svg} from './kit';
import {TiviTat} from './canh/dem-cup-dien';
import {KeThu} from './canh/trua-he';
import {SceneProps} from './types';
import './fonts';

const BW = 1080, BH = 1350;

/** Dải chân ảnh: logo nhỏ + tên page. */
const ChanAnh: React.FC<{dark?: boolean}> = ({dark}) =>
  <div style={{position: 'absolute', left: 0, right: 0, bottom: 34, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 16}}>
    <Img src={staticFile('logo.png')} style={{width: 84, height: 84, borderRadius: '50%', border: '4px solid #FFF6E5'}} />
    <div style={{fontFamily: FONT.tieuDe, fontWeight: 800, fontSize: 44, color: dark ? '#FFF6E5' : '#7A3B12', ...(dark ? outline('rgba(20,10,30,.6)', 8) : {})}}>Hiên Rừng Nhỏ</div>
  </div>;

const TieuDe: React.FC<{children: React.ReactNode; top: number; size?: number; color?: string; stroke?: string}> = ({children, top, size = 104, color = '#FFF8EC', stroke = '#7A3B12'}) =>
  <div style={{position: 'absolute', left: 40, right: 40, top, textAlign: 'center', fontFamily: FONT.tieuDe, fontWeight: 800, fontSize: size, lineHeight: 1.08, color, ...outline(stroke, size / 6)}}>{children}</div>;

// ---------- Bài 1: mời ngồi xuống hiên ----------
export const AnhChao: React.FC = () => <AbsoluteFill>
  <Sky c={['#2B2F6B', '#7A5A9A', '#F2A27E', '#FFD6A0']} stops={[0, 40, 75, 100]} />
  <Stars n={40} seed="ac" yMax={500} />
  <Moon x={860} y={300} r={70} />
  <Palm x={980} y={900} s={0.9} flip dark />
  <Svg>
    <path d="M-40,0 L1120,0 L1120,90 L-40,160Z" fill="#5A3A3E" /><path d="M-40,160 L1120,90 L1120,120 L-40,190Z" fill="#3E2A2E" />
    <rect x={40} y={170} width={44} height={900} fill="#6A4A4E" /><rect x={990} y={110} width={44} height={960} fill="#6A4A4E" />
    <path d="M-40,1060 L1120,1060 L1120,1400 L-40,1400Z" fill="#8A6A6E" /><rect x={-40} y={1060} width={1160} height={26} fill="#A88488" />
  </Svg>
  <Glow x={540} y={900} r={620} color="#FFB45C" op={0.8} id="ac" flicker={false} />
  <Chong x={540} y={1180} s={1.05} />
  <DenDau x={800} y={1125} s={0.9} />
  <Char src="xu_cuoi" x={400} y={1150} h={430} anim="still" from="none" />
  <Char src="do_vaytay" x={620} y={1155} h={450} anim="still" from="none" flip />
  <Fireflies n={10} seed="ac" area={[100, 500, 980, 900]} size={0.8} />
  <TieuDe top={230}>Mời bạn ngồi<br />xuống hiên</TieuDe>
  <div style={{position: 'absolute', left: 0, right: 0, top: 480, textAlign: 'center', fontFamily: FONT.tieuDe, fontWeight: 700, fontSize: 46, color: '#FFE9C7', ...outline('rgba(40,20,40,.7)', 8)}}>
    nghe một câu chuyện nhỏ nha</div>
  <ChanAnh dark />
</AbsoluteFill>;

// ---------- Bài 2: làm quen Đô & Xu ----------
const The: React.FC<{x: number; ten: string; mau: string; dong: string[]}> = ({x, ten, mau, dong}) =>
  <div style={{position: 'absolute', left: x, top: 845, width: 470}}>
    <div style={{display: 'inline-block', background: mau, color: '#fff', borderRadius: 22, padding: '4px 30px', fontFamily: FONT.tieuDe, fontWeight: 800, fontSize: 58, transform: 'rotate(-3deg)', border: '5px solid #fff', boxShadow: '0 8px 0 rgba(0,0,0,.15)'}}>{ten}</div>
    <div style={{marginTop: 14, background: '#FFFBF2', borderRadius: 26, padding: '16px 22px', fontFamily: FONT.tieuDe, fontWeight: 600, fontSize: 32, lineHeight: 1.3, color: '#5A2E0E', boxShadow: '0 8px 0 rgba(120,60,30,.18)'}}>
      {dong.map((d, i) => <div key={i}>• {d}</div>)}</div>
  </div>;

export const AnhDoXu: React.FC = () => <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 40%, #FFF6E5 0%, #FBE3BC 70%, #F2C994 100%)'}}>
  <Cloud x={120} y={330} s={0.8} /><Cloud x={880} y={260} s={0.6} />
  <Svg>{[[60, 120, 30], [1000, 150, -20], [80, 900, 60], [1010, 860, 140]].map(([x, y, r], i) =>
    <g key={i} transform={`translate(${x},${y}) rotate(${r})`}><path d="M0,40 C0,10 15,-10 40,-10 C40,15 25,40 0,40Z" fill="#8CC57A" /><path d="M-30,10 C-30,-20 -15,-40 10,-40 C10,-15 -5,10 -30,10Z" fill="#6BAE63" /></g>)}</Svg>
  <TieuDe top={60} size={92}>Làm quen với<br />Đô &amp; Xu</TieuDe>
  <Img src={staticFile('nv/xu_dung.png')} style={{position: 'absolute', height: 580, left: 120, top: 270}} />
  <Img src={staticFile('nv/do_dung.png')} style={{position: 'absolute', height: 620, left: 560, top: 240}} />
  <The x={50} ten="Xu" mau="#3E7BB8" dong={['nón cói, váy hoa', 'hay hỏi "sao vậy anh Hai?"', 'sợ ma mà vẫn đòi nghe']} />
  <The x={560} ten="Đô" mau={MAU.do} dong={['nón đỏ đội ngược', 'thả diều, bắt đom đóm', 'giỏi mọi thứ, trừ ngủ trưa']} />
  <div style={{position: 'absolute', left: 0, right: 0, top: 1135, textAlign: 'center', fontFamily: FONT.tieuDe, fontWeight: 800, fontSize: 46, color: '#7A3B12'}}>Bạn giống Đô hay giống Xu?</div>
  <ChanAnh />
</AbsoluteFill>;

// ---------- Bài 3, 4: áp phích tập phim (cắt từ cảnh thật trong video) ----------
const lt = (w: string, s: number) => [{text: '', s: 0, e: s, words: []}, {text: w, s, e: s + 40, words: [{w, s, e: s + 10}]}];
const fake = (lines: any): SceneProps => ({dur: 120, lines, sc: {canh: '', start: 0, end: 4, lines: []}, tl: {id: 'tap03', so: 0, ten: '', fps: 30, total: 4, scenes: []}});

const Poster: React.FC<{so: number; ten: string; phu: string; children: React.ReactNode; dark?: boolean}> = ({so, ten, phu, children, dark}) => <AbsoluteFill style={{background: '#000'}}>
  <div style={{position: 'absolute', left: 0, top: -440, width: 1080, height: 1920}}>{children}</div>
  <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,.45) 0%, rgba(0,0,0,0) 30%, rgba(0,0,0,0) 78%, rgba(0,0,0,.45) 100%)'}} />
  <div style={{position: 'absolute', left: 540, top: 70, transform: 'translateX(-50%) rotate(-3deg)', whiteSpace: 'nowrap', background: MAU.do, borderRadius: 28, padding: '14px 50px 20px',
    border: '6px dashed #FFE9C7', boxShadow: '0 14px 0 rgba(0,0,0,.25)', textAlign: 'center'}}>
    <div style={{fontFamily: FONT.tieuDe, fontWeight: 600, fontSize: 36, color: '#FFE9C7', display: 'flex', gap: 10, alignItems: 'center', justifyContent: 'center'}}><LaCay size={34} color="#BFF0A8" />Chuyện ở Hiên Rừng Nhỏ · Tập {so}</div>
    <div style={{fontFamily: FONT.tieuDe, fontWeight: 800, fontSize: 100, color: '#fff', lineHeight: 1.05}}>{ten}</div>
  </div>
  <div style={{position: 'absolute', left: 60, right: 60, top: 300, textAlign: 'center', whiteSpace: 'pre-line', fontFamily: FONT.tieuDe, fontWeight: 800, fontSize: 50, lineHeight: 1.2, color: '#fff', ...outline('#2B1D14', 10)}}>{phu}</div>
  <div style={{position: 'absolute', left: 540, bottom: 150, transform: 'translateX(-50%)', background: 'rgba(255,248,236,.95)', borderRadius: 50, padding: '12px 40px',
    fontFamily: FONT.tieuDe, fontWeight: 800, fontSize: 40, color: '#7A3B12', whiteSpace: 'nowrap', display: 'flex', alignItems: 'center', gap: 14}}>
    <span style={{display: 'inline-block', width: 0, height: 0, borderTop: '16px solid transparent', borderBottom: '16px solid transparent', borderLeft: `26px solid ${MAU.do}`}} />Xem video</div>
  <ChanAnh dark />
</AbsoluteFill>;

export const AnhTap2: React.FC = () => <Poster so={2} ten="Trưa hè trốn ngủ" phu={'Hồi nhỏ, kẻ thù lớn nhất của tụi mình...'}>
  <KeThu {...fake(lt('giấc', 40))} /></Poster>;

export const AnhTap3: React.FC = () => <Poster so={3} ten="Đêm cúp điện" phu={'Có một thứ hồi nhỏ tụi mình\nmong còn hơn Tết...'} dark>
  <TiviTat {...fake(lt('cúp', 40))} /></Poster>;

// ---------- Bài 5: kéo tương tác ----------
export const AnhKeChuyen: React.FC = () => <AbsoluteFill>
  <Sky c={['#3A2E5C', '#7A4E6E', '#E39A72']} />
  <Stars n={50} seed="kc" yMax={700} />
  <Glow x={540} y={1050} r={700} color="#FFB45C" op={0.85} id="kc" flicker={false} />
  <TieuDe top={70} size={84}>Hiên Rừng Nhỏ<br />muốn nghe bạn kể</TieuDe>
  <div style={{position: 'absolute', left: 80, right: 80, top: 330, background: '#FFFBF2', borderRadius: 40, padding: '34px 40px', textAlign: 'center', boxShadow: '0 14px 0 rgba(60,20,30,.3)', fontFamily: FONT.tieuDe}}>
    <div style={{fontSize: 40, fontWeight: 700, color: MAU.reu}}>Trả lời một dòng thôi:</div>
    <div style={{fontSize: 64, fontWeight: 800, color: '#7A3B12', lineHeight: 1.15, marginTop: 8}}>Năm sinh của bạn<br />+ một món đồ tuổi thơ<br />bạn nhớ nhất</div>
    <div style={{marginTop: 22, display: 'inline-block', background: MAU.vang, borderRadius: 20, padding: '8px 26px', fontSize: 40, fontWeight: 700, color: '#5A2E0E'}}>1988 · cây đèn dầu đêm cúp điện</div>
  </div>
  <DenDau x={540} y={1150} s={1.3} />
  <Char src="xu_tomo" x={250} y={1180} h={380} anim="still" from="none" />
  <Char src="do_ok" x={830} y={1180} h={400} anim="still" from="none" flip />
  <ChanAnh dark />
</AbsoluteFill>;

export const BAI_DANG: Record<string, [React.FC, number]> = {AnhChao: [AnhChao, 90], AnhDoXu: [AnhDoXu, 90], AnhTap2: [AnhTap2, 80], AnhTap3: [AnhTap3, 64], AnhKeChuyen: [AnhKeChuyen, 90]};
export {BW, BH};
