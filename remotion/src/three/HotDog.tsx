import React from 'react';
import {spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {C} from '../brand';

// Low-poly hot dog + soda cup combo on a turntable.
export const HotDog3D: React.FC<{at?: number}> = ({at}) => {
  const cur = useCurrentFrame();
  const f = at ?? cur; // `at` pins the pose (thumbnails)
  const {fps} = useVideoConfig();
  const pop = spring({frame: f, fps, config: {damping: 12}});
  return (
    <group rotation={[0.35, f / 60, 0]} scale={pop}>
      <group position={[-1.2, 0, 0]}>
        <mesh rotation={[0, 0, Math.PI / 2]} position={[0, -0.15, 0.18]}>
          <capsuleGeometry args={[0.38, 2.6, 4, 8]} />
          <meshStandardMaterial color="#E0B070" flatShading />
        </mesh>
        <mesh rotation={[0, 0, Math.PI / 2]} position={[0, -0.15, -0.18]}>
          <capsuleGeometry args={[0.38, 2.6, 4, 8]} />
          <meshStandardMaterial color="#D9A562" flatShading />
        </mesh>
        <mesh rotation={[0, 0, Math.PI / 2]} position={[0, 0.12, 0]}>
          <capsuleGeometry args={[0.24, 3.2, 4, 8]} />
          <meshStandardMaterial color="#A8432B" flatShading />
        </mesh>
        <mesh rotation={[0, 0, Math.PI / 2]} position={[0, 0.37, 0]}>
          <torusGeometry args={[0.08, 0.04, 4, 6]} />
          <meshStandardMaterial color={C.gold} />
        </mesh>
      </group>
      <group position={[1.9, 0.3, 0]}>
        <mesh>
          <cylinderGeometry args={[0.65, 0.48, 1.9, 10]} />
          <meshStandardMaterial color={C.cream} flatShading />
        </mesh>
        <mesh position={[0, 0.2, 0]}>
          <cylinderGeometry args={[0.6, 0.55, 0.5, 10]} />
          <meshStandardMaterial color={C.green} flatShading />
        </mesh>
        <mesh position={[0, 1.0, 0]}>
          <cylinderGeometry args={[0.68, 0.68, 0.1, 10]} />
          <meshStandardMaterial color="#FFFFFF" flatShading />
        </mesh>
        <mesh position={[0.15, 1.5, 0]} rotation={[0, 0, -0.2]}>
          <cylinderGeometry args={[0.05, 0.05, 1.1, 6]} />
          <meshStandardMaterial color={C.gold} />
        </mesh>
      </group>
    </group>
  );
};
