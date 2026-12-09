import React from 'react';
import {AbsoluteFill, Audio, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FPS} from '../brand';
import {TITLE} from '../fonts';
import {PlaceholderBanner} from '../components/Frame';
import {SceneView} from '../scenes';
import type {Episode} from '../types';

export const episodeFrames = (ep: Episode) => ep.scenes.reduce((a, s) => a + Math.round(s.seconds * FPS), 0);

// Each scene fades in over 8 frames so cuts never feel abrupt.
const Fade: React.FC<{children: React.ReactNode}> = ({children}) => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{opacity: interpolate(f, [0, 8], [0, 1], {extrapolateRight: 'clamp'})}}>{children}</AbsoluteFill>;
};

const Captions: React.FC<{ep: Episode}> = ({ep}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  const c = ep.captions?.find((x) => t >= x.start && t < x.end);
  if (!c) return null;
  return (
    <div style={{position: 'absolute', bottom: 520, left: 60, right: 60, textAlign: 'center'}}>
      <span style={{fontFamily: TITLE, fontWeight: 700, fontSize: 64, color: C.ink, background: C.gold, padding: '6px 18px', borderRadius: 10, boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone', lineHeight: 1.4}}>
        {c.text}
      </span>
    </div>
  );
};

export const EpisodeVideo: React.FC<{ep: Episode}> = ({ep}) => {
  const {width, height} = useVideoConfig();
  const vertical = height > width;
  let from = 0;
  return (
    <AbsoluteFill style={{background: C.cream}}>
      {ep.scenes.map((s) => {
        const d = Math.round(s.seconds * FPS);
        const el = (
          <Sequence key={s.id} from={from} durationInFrames={d} name={`${s.id} (${s.type})`}>
            <Fade>
              <SceneView s={s} ep={ep} vertical={vertical} />
            </Fade>
          </Sequence>
        );
        from += d;
        return el;
      })}
      {ep.audio && <Audio src={staticFile(ep.audio)} />}
      {vertical && <Captions ep={ep} />}
      {ep.placeholder && <PlaceholderBanner />}
    </AbsoluteFill>
  );
};
