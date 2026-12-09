import React from 'react';
import {AbsoluteFill} from 'remotion';
import {C} from '../brand';
import {TITLE} from '../fonts';

// Cream background, subtle paper grain via gradient. Every scene sits in this.
export const Frame: React.FC<{children: React.ReactNode; dark?: boolean}> = ({children, dark}) => (
  <AbsoluteFill
    style={{
      background: dark
        ? `radial-gradient(circle at 50% 40%, #1B3A2A, ${C.ink})`
        : `radial-gradient(circle at 50% 35%, #FBF8F0, ${C.cream} 70%)`,
      fontFamily: TITLE,
      color: dark ? C.cream : C.ink,
    }}
  >
    {children}
  </AbsoluteFill>
);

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
