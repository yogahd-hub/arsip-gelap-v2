import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#0c0c0e';
const BESI = '#4a4a4e', KUNINGAN = '#b8923a';

// Pintu lipat teralis besi lift kuno di depan kamera (layar penuh). pose: celah (default: dua daun, celah lebar di tengah)
// | rapat (kisi penuh di depan wajah, lubang belah ketupat besar)
const Leaf: React.FC<{x: number; w: number; n: number}> = ({x, w, n}) => {
  const st = w / n;
  return <g>
    {Array.from({length: n + 1}, (_, i) => <rect key={i} x={x + i * st - 9} y="0" width="18" height="1920" fill={BESI} stroke={INK} strokeWidth="4" />)}
    {Array.from({length: n}, (_, i) => Array.from({length: Math.ceil(1920 / (st * 1.6))}, (_, j) => <g key={`${i}${j}`}>
      <line x1={x + i * st} y1={j * st * 1.6} x2={x + (i + 1) * st} y2={(j + 1) * st * 1.6} stroke={BESI} strokeWidth="11" />
      <line x1={x + (i + 1) * st} y1={j * st * 1.6} x2={x + i * st} y2={(j + 1) * st * 1.6} stroke={BESI} strokeWidth="11" />
    </g>))}
  </g>;
};
const TeralisDepan: React.FC<AssetProps> = ({pose}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    {pose === 'rapat' ? <Leaf x={-60} w={1200} n={4} /> : <>
      <Leaf x={-40} w={400} n={3} />
      <Leaf x={720} w={400} n={3} />
      <rect x="340" y="0" width="30" height="1920" fill={BESI} stroke={INK} strokeWidth="5" />
      <rect x="710" y="0" width="30" height="1920" fill={BESI} stroke={INK} strokeWidth="5" />
      <rect x="320" y="980" width="26" height="140" rx="10" fill={KUNINGAN} stroke={INK} strokeWidth="5" />
    </>}
    <rect x="0" y="0" width="1080" height="34" fill={BESI} stroke={INK} strokeWidth="5" />
  </svg>
);
export default TeralisDepan;
