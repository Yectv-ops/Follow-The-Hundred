import React from 'react';
import {ThreeCanvas} from '@remotion/three';
import {useVideoConfig} from 'remotion';
import {C} from '../brand';

// Shared lighting + canvas for all low-poly 3D scenes. flatShading everywhere = stylised look.
export const Stage: React.FC<{children: React.ReactNode; camera?: [number, number, number]; fov?: number}> = ({
  children,
  camera = [0, 2, 9],
  fov = 40,
}) => {
  const {width, height} = useVideoConfig();
  return (
    <ThreeCanvas width={width} height={height} camera={{position: camera, fov}} style={{background: 'transparent'}}>
      <ambientLight intensity={0.9} color={C.cream} />
      <directionalLight position={[5, 8, 6]} intensity={1.6} />
      <directionalLight position={[-6, 3, -4]} intensity={0.5} color={C.slice3} />
      {children}
    </ThreeCanvas>
  );
};
