import React from 'react';
import {Composition, Still, staticFile} from 'remotion';
import {BAI_DANG} from './BaiDang';
import {Tap} from './Tap';
import {Tap3D, DAI_3D} from './Tap3D';
import {Tap2MuaDong, DAI_MD} from './Tap2MuaDong';
import {Tap4Reels, Tap4TikTok, DAI_R, DAI_T} from './Tap4TruaHe';
import {Tap8, DAI_8} from './Tap8ChuyenTau';
import {Logo, Banner} from './NhanDien';
import {Timeline} from './types';
import {ThuRig} from './ThuRig';
import {ThuCanh} from './ThuCanh';

export const Root: React.FC = () => <>
  <Composition id="Tap" component={Tap} width={1080} height={1920} fps={30} durationInFrames={30}
    defaultProps={{id: 'tap03', tl: null as Timeline | null}}
    calculateMetadata={async ({props}) => {
      const tl: Timeline = await (await fetch(staticFile(`tap/${props.id}/timeline.json`))).json();
      return {fps: tl.fps, durationInFrames: Math.ceil(tl.total * tl.fps), props: {...props, tl}};
    }} />
  <Composition id="Tap01-3D" component={Tap3D} width={1080} height={1920} fps={30} durationInFrames={DAI_3D}
    defaultProps={{tl: null as Timeline | null}}
    calculateMetadata={async ({props}) => ({props: {...props, tl: await (await fetch(staticFile('tap/tap01_3d/timeline.json'))).json()}})} />
  <Composition id="Tap02-MuaDong" component={Tap2MuaDong} width={1080} height={1920} fps={30} durationInFrames={DAI_MD}
    defaultProps={{nhac: null as string | null, tuGiay: 0}} />
  <Composition id="Tap04-Reels" component={Tap4Reels} width={1080} height={1920} fps={30} durationInFrames={DAI_R} />
  <Composition id="Tap04-TikTok" component={Tap4TikTok} width={1080} height={1920} fps={30} durationInFrames={DAI_T} />
  <Composition id="Tap08" component={Tap8} width={1080} height={1920} fps={30} durationInFrames={DAI_8} />
  <Composition id="ThuRig" component={ThuRig} width={1080} height={1920} fps={30} durationInFrames={150} />
  <Composition id="ThuCanh" component={ThuCanh} width={1080} height={1920} fps={30} durationInFrames={300} />
  <Still id="Logo" component={Logo} width={1080} height={1080} defaultProps={{chu: true}} />
  <Still id="LogoKhongChu" component={Logo} width={1080} height={1080} defaultProps={{chu: false}} />
  <Still id="Banner" component={Banner} width={1640} height={624} />
  {Object.entries(BAI_DANG).map(([id, [C]]) =>
    <Composition key={id} id={id} width={1080} height={1350} fps={30} durationInFrames={120} component={C} />)}
</>;
