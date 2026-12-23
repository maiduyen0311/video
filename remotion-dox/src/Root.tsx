import {Composition, staticFile} from 'remotion';
import {Intro} from './Intro';
import {TapDoXu, Hud} from './TapDoXu';
export const Root = () => (
  <>
    <Composition id="Intro" component={Intro} durationInFrames={60 * 8} fps={60} width={1920} height={1080} />
    <Composition id="TapDoXu" component={TapDoXu} width={1920} height={1080} fps={60} durationInFrames={60}
      defaultProps={{code: 'khunglong04', hud: null as Hud | null}}
      calculateMetadata={async ({props}) => {
        const hud: Hud = await (await fetch(staticFile(`${props.code}/hud.json`))).json();
        return {fps: hud.fps, durationInFrames: Math.ceil(hud.total * hud.fps), props: {...props, hud}};
      }} />
  </>
);
