import React, {useMemo} from 'react';
import * as THREE from 'three';
import {RoundedBox} from '@react-three/drei';
import {spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {C} from '../brand';
import {MONO} from '../fonts';
import {useCanvasTexture} from './useCanvasTexture';

// Stylised hot dog + soda combo with a hanging price tag. No brand marks.
const lathe = (pts: [number, number][], seg = 48) => new THREE.LatheGeometry(pts.map(([x, y]) => new THREE.Vector2(x, y)), seg);

const Bun: React.FC<{side: 1 | -1}> = ({side}) => (
  <mesh position={[0, -0.12, 0.2 * side]} rotation={[0, 0, Math.PI / 2]} scale={[1, 1, 0.78]} castShadow>
    <capsuleGeometry args={[0.4, 2.7, 12, 32]} />
    <meshPhysicalMaterial color="#C98A45" roughness={0.7} sheen={0.5} sheenColor="#F0C27F" />
  </mesh>
);

const Mustard: React.FC = () => {
  const geo = useMemo(() => {
    const pts: THREE.Vector3[] = [];
    for (let i = 0; i <= 60; i++) {
      const x = -1.5 + (3 * i) / 60;
      pts.push(new THREE.Vector3(x, 0.38 + Math.cos(i * 0.9) * 0.02, Math.sin(i * 0.9) * 0.12));
    }
    return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 240, 0.045, 10, false);
  }, []);
  return (
    <mesh geometry={geo} castShadow>
      <meshPhysicalMaterial color="#E8B52A" roughness={0.35} clearcoat={0.6} />
    </mesh>
  );
};

const Cup: React.FC = () => {
  const body = useMemo(() => lathe([[0, -1], [0.48, -1], [0.5, -0.98], [0.66, 0.9], [0.68, 0.95], [0, 0.95]]), []);
  const lid = useMemo(() => lathe([[0, 1.18], [0.18, 1.17], [0.55, 1.08], [0.72, 1.0], [0.74, 0.93], [0.66, 0.9]]), []);
  const band = useCanvasTexture(
    1024,
    512,
    (g) => {
      g.fillStyle = '#FAF7EF';
      g.fillRect(0, 0, 1024, 512);
      g.fillStyle = C.green;
      g.fillRect(0, 190, 1024, 120);
      g.fillStyle = C.gold;
      g.fillRect(0, 320, 1024, 18);
    },
    'cup',
  );
  return (
    <group>
      <mesh geometry={body} castShadow>
        <meshPhysicalMaterial key={band ? band.uuid : "none"} map={band ?? undefined} color={band ? '#FFFFFF' : C.cream} roughness={0.45} clearcoat={0.3} />
      </mesh>
      <mesh geometry={lid} castShadow>
        <meshPhysicalMaterial color="#FFFFFF" roughness={0.25} transmission={0.2} thickness={0.1} />
      </mesh>
      <mesh position={[0.18, 1.6, 0]} rotation={[0, 0, -0.18]} castShadow>
        <cylinderGeometry args={[0.045, 0.045, 1.3, 16]} />
        <meshPhysicalMaterial color={C.gold} roughness={0.3} clearcoat={0.5} />
      </mesh>
    </group>
  );
};

const PriceTag: React.FC<{text: string; swing: number}> = ({text, swing}) => {
  const tex = useCanvasTexture(
    512,
    320,
    (g) => {
      g.fillStyle = C.cream;
      g.fillRect(0, 0, 512, 320);
      g.strokeStyle = C.ink;
      g.lineWidth = 10;
      g.strokeRect(5, 5, 502, 310);
      g.fillStyle = C.green;
      g.font = `700 150px "${MONO}"`;
      g.textAlign = 'center';
      g.textBaseline = 'middle';
      g.fillText(text, 256, 175);
    },
    `tag-${text}`,
  );
  return (
    <group position={[0.2, 1.75, 0.6]} rotation={[0, -0.25, swing]}>
      <mesh position={[0, 0.45, 0]}>
        <cylinderGeometry args={[0.008, 0.008, 0.9, 6]} />
        <meshStandardMaterial color={C.ink} />
      </mesh>
      <RoundedBox args={[1.2, 0.75, 0.03]} radius={0.06} smoothness={4} castShadow>
        <meshStandardMaterial attach="material" color={C.cream} />
      </RoundedBox>
      <mesh position={[0, 0, 0.017]}>
        <planeGeometry args={[1.12, 0.7]} />
        <meshStandardMaterial key={tex ? tex.uuid : "none"} map={tex ?? undefined} roughness={0.8} />
      </mesh>
    </group>
  );
};

export const HotDog3D: React.FC<{at?: number; price?: string}> = ({at, price = '$1.50'}) => {
  const cur = useCurrentFrame();
  const f = at ?? cur; // `at` pins the pose (thumbnails)
  const {fps} = useVideoConfig();
  const pop = spring({frame: f, fps, config: {damping: 13, mass: 0.8}});
  const tagIn = spring({frame: f - 14, fps, config: {damping: 9}});
  const swing = Math.sin(f / 9) * 0.12 * Math.exp(-f / 70);
  return (
    <group rotation={[0.22, -0.45 + f / 160, 0]} scale={pop * 0.92} position={[0.1, -0.5, 0]}>
      {/* paper tray */}
      <RoundedBox args={[3.9, 0.22, 1.25]} radius={0.08} smoothness={4} position={[-1.0, -0.62, 0]} castShadow receiveShadow>
        <meshStandardMaterial attach="material" color="#F7F3E8" roughness={0.9} />
      </RoundedBox>
      <group position={[-1.0, 0, 0]}>
        <Bun side={1} />
        <Bun side={-1} />
        <mesh position={[0, 0.14, 0]} rotation={[0, 0, Math.PI / 2]} castShadow>
          <capsuleGeometry args={[0.24, 3.25, 12, 32]} />
          <meshPhysicalMaterial color="#A8432B" roughness={0.35} clearcoat={0.8} clearcoatRoughness={0.25} />
        </mesh>
        <Mustard />
      </group>
      <group position={[1.75, 0.42, -0.35]}>
        <Cup />
      </group>
      <group scale={tagIn}>
        <PriceTag text={price} swing={swing} />
      </group>
    </group>
  );
};
