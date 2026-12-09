import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {C} from '../brand';

// Stylised $100 bill drawn on a canvas texture (no real currency artwork).
const useBillTexture = () =>
  useMemo(() => {
    const cv = document.createElement('canvas');
    cv.width = 1024;
    cv.height = 436;
    const g = cv.getContext('2d')!;
    g.fillStyle = '#CFE0CF';
    g.fillRect(0, 0, 1024, 436);
    g.strokeStyle = C.green;
    g.lineWidth = 14;
    g.strokeRect(20, 20, 984, 396);
    g.lineWidth = 3;
    g.strokeRect(44, 44, 936, 348);
    g.beginPath();
    g.arc(512, 218, 120, 0, Math.PI * 2);
    g.fillStyle = C.slice3;
    g.fill();
    g.stroke();
    g.fillStyle = C.green;
    g.font = 'bold 120px monospace';
    g.fillText('100', 70, 160);
    g.fillText('100', 760, 380);
    g.font = 'bold 150px monospace';
    g.textAlign = 'center';
    g.fillText('$', 512, 270);
    const t = new THREE.CanvasTexture(cv);
    t.colorSpace = THREE.SRGBColorSpace;
    return t;
  }, []);

// pieces: dollar values of each slice (sum ~100). The bill spins in, then splits along x.
export const Bill3D: React.FC<{pieces?: number[]; splitAt?: number; at?: number}> = ({pieces = [100], splitAt = 45, at}) => {
  const cur = useCurrentFrame();
  const f = at ?? cur; // `at` pins the pose (thumbnails)
  const {fps} = useVideoConfig();
  const tex = useBillTexture();
  const W = 6.2;
  const H = 2.64;
  const enter = spring({frame: f, fps, config: {damping: 14}});
  const split = spring({frame: f - splitAt, fps, config: {damping: 16}});
  const total = pieces.reduce((a, b) => a + b, 0);
  let acc = 0;
  return (
    <group rotation={[-0.25 + 0.25 * enter, (1 - enter) * Math.PI * 1.5 + Math.sin(f / 50) * 0.08, 0]} position={[0, (1 - enter) * 4, 0]}>
      {pieces.map((p, i) => {
        const w = (p / total) * W;
        const u0 = acc / total;
        acc += p;
        const u1 = acc / total;
        const cx = -W / 2 + (u0 + u1) * W / 2;
        const off = (i - (pieces.length - 1) / 2) * 0.35 * split;
        const geo = new THREE.BoxGeometry(w, H, 0.03);
        // remap UVs of front face so each slice shows its part of the bill
        const uv = geo.attributes.uv as THREE.BufferAttribute;
        for (let k = 0; k < uv.count; k++) uv.setX(k, u0 + uv.getX(k) * (u1 - u0));
        return (
          <mesh key={i} geometry={geo} position={[cx + off, Math.sin(i * 1.7) * 0.25 * split, i * 0.02 * split]} rotation={[0, 0, (i - 2) * 0.03 * split]}>
            <meshStandardMaterial map={tex} roughness={0.8} />
          </mesh>
        );
      })}
    </group>
  );
};

export const billFade = (f: number) => interpolate(f, [0, 10], [0, 1], {extrapolateRight: 'clamp'});
