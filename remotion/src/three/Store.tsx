import React from 'react';
import {interpolate, useCurrentFrame} from 'remotion';
import {C} from '../brand';

// Generic low-poly warehouse club (no real logos). Camera orbits slowly.
const Car: React.FC<{p: [number, number, number]; c: string}> = ({p, c}) => (
  <group position={p}>
    <mesh position={[0, 0.25, 0]}>
      <boxGeometry args={[1.1, 0.4, 0.55]} />
      <meshStandardMaterial color={c} flatShading />
    </mesh>
    <mesh position={[-0.05, 0.55, 0]}>
      <boxGeometry args={[0.6, 0.3, 0.5]} />
      <meshStandardMaterial color={C.cream} flatShading />
    </mesh>
  </group>
);

export const Store3D: React.FC<{at?: number}> = ({at}) => {
  const cur = useCurrentFrame();
  const f = at ?? cur; // `at` pins the pose (thumbnails)
  const a = interpolate(f, [0, 300], [-0.5, 0.3]);
  const cars: [number, number, number][] = [];
  for (let r = 0; r < 3; r++) for (let k = 0; k < 7; k++) if ((r * 7 + k) % 3 !== 1) cars.push([-6 + k * 2, 0, 4 + r * 1.6]);
  return (
    <group rotation={[0, a, 0]} position={[0, -1.6, -2]}>
      <mesh rotation={[-Math.PI / 2, 0, 0]}>
        <planeGeometry args={[40, 30]} />
        <meshStandardMaterial color="#CFC8B6" />
      </mesh>
      <mesh position={[0, 1.6, -2]}>
        <boxGeometry args={[14, 3.2, 6]} />
        <meshStandardMaterial color="#D9D4C7" flatShading />
      </mesh>
      <mesh position={[0, 3.25, -2]}>
        <boxGeometry args={[14.2, 0.15, 6.2]} />
        <meshStandardMaterial color={C.ink} flatShading />
      </mesh>
      <mesh position={[0, 2.5, 1.02]}>
        <boxGeometry args={[14, 0.5, 0.05]} />
        <meshStandardMaterial color={C.green} flatShading />
      </mesh>
      <mesh position={[0, 0.8, 1.02]}>
        <boxGeometry args={[3, 1.6, 0.05]} />
        <meshStandardMaterial color={C.ink} flatShading />
      </mesh>
      {cars.map((p, i) => (
        <Car key={i} p={p} c={[C.slice1, C.gold, C.slice2, '#9A9A9A', C.slice3][i % 5]} />
      ))}
    </group>
  );
};
