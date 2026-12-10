import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {C} from '../brand';
import {TITLE} from '../fonts';

// Cream background, subtle paper grain via gradient. Every scene sits in this.
export const Frame: React.FC<{children: React.ReactNode; dark?: boolean}> = ({children, dark}) => {
  const f = useCurrentFrame();
  // the light source drifts slowly so even text-only scenes keep moving
  const x = 50 + Math.sin(f / 90) * 12;
  const y = 38 + Math.cos(f / 110) * 8;
  return (
    <AbsoluteFill
      style={{
        background: dark
          ? `radial-gradient(circle at ${x}% ${y}%, #22483A, ${C.ink} 75%)`
          : `radial-gradient(circle at ${x}% ${y}%, #FFFDF7, ${C.cream} 65%, #EAE3D3)`,
        fontFamily: TITLE,
        color: dark ? C.cream : C.ink,
      }}
    >
      {children}
    </AbsoluteFill>
  );
};

export const PlaceholderBanner: React.FC = () => (
  <div
    style={{
      position: 'absolute',
      top: 0,
      left: 0,
      right: 0,
      padding: 8,
      background: '#B3261E',
      color: 'white',
      fontFamily: 'monospace',
      fontSize: 24,
      textAlign: 'center',
      zIndex: 100,
    }}
  >
    PLACEHOLDER NUMBERS — NOT FOR PUBLISHING
  </div>
);
