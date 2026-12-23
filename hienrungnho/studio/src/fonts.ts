import {continueRender, delayRender, staticFile} from 'remotion';

const nap = (family: string, file: string, desc?: FontFaceDescriptors) => {
  if (typeof FontFace === 'undefined') return;
  const h = delayRender(`font ${family}`);
  const ff = new FontFace(family, `url(${staticFile('fonts/' + file)})`, desc);
  ff.load().then(() => { (document.fonts as any).add(ff); continueRender(h); }).catch(e => { console.error(e); continueRender(h); });
};
nap('Baloo2', 'Baloo2.ttf', {weight: '400 800'});
nap('LoraItalic', 'Lora-Italic.ttf', {weight: '400 700', style: 'normal'});
nap('PatrickHand', 'PatrickHand.ttf');
nap('Pangolin', 'Pangolin.ttf');
