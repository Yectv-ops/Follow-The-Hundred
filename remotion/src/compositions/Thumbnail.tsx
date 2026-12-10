import React from 'react';
import {AbsoluteFill} from 'remotion';
import {C} from '../brand';
import {MONO, TITLE} from '../fonts';
import {Stage} from '../three/Stage';
import {Bill3D} from '../three/Bill';
import {HotDog3D} from '../three/HotDog';
import {Store3D} from '../three/Store';
import {PlaceholderBanner} from '../components/Frame';
import type {Episode} from '../types';

// 1280x720: one object + one number + <=4 words (CLAUDE.md section 5).
export const Thumbnail: React.FC<{ep: Episode}> = ({ep}) => {
  const t = ep.thumbnail ?? {object: 'bill' as const, number: '$100', words: 'Where it goes'};
  return (
    <AbsoluteFill style={{background: `radial-gradient(circle at 70% 50%, #FFFFFF, ${C.cream} 65%)`}}>
      <AbsoluteFill style={{left: 300}}>
        {/* at: 3D objects animate in, so pin them at a settled pose. */}
        <Stage camera={[0, 1.2, 10.5]}>
          {t.object === 'hotdog' ? <HotDog3D at={50} /> : t.object === 'store' ? <Store3D at={150} /> : <Bill3D at={30} />}
        </Stage>
      </AbsoluteFill>
      <div style={{position: 'absolute', left: 60, top: 150, fontFamily: MONO, fontWeight: 700, fontSize: 210, color: C.green, lineHeight: 1}}>{t.number}</div>
      <div style={{position: 'absolute', left: 64, top: 400, width: 560, fontFamily: TITLE, fontWeight: 700, fontSize: 88, color: C.ink, lineHeight: 1}}>{t.words}</div>
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: 36, display: 'flex'}}>
        {ep.split.slices.map((s, i) => (
          <div key={i} style={{flex: s.value, background: s.profit ? C.gold : [C.green, C.slice1, C.slice2, C.slice3][i % 4]}} />
        ))}
      </div>
      {ep.placeholder && <PlaceholderBanner />}
    </AbsoluteFill>
  );
};
