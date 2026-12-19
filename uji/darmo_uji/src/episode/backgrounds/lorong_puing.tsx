import React from 'react';
import type {AssetProps} from '../../engine/types';

// Lorong dalam rumah, gelap, lantai ubin pecah penuh puing; di ujung lorong pintu kayu tua berayun sedikit
// tanpa angin. Seberkas cahaya oranye dari jendela pecah di kiri.
const INK = '#08090b';
const LorongPuing: React.FC<AssetProps> = ({frame}) => {
  const t = frame / 30;
  const vx = 540, vy = 900;
  const swing = 10 + Math.sin(t * 1.1) * 9;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width="1080" height="1920" fill="#08090a" />
      <path d={`M0 0 L${vx - 170} ${vy - 300} L${vx - 170} ${vy + 230} L0 1920 Z`} fill="#3d3b35" stroke={INK} strokeWidth="10" />
      <path d={`M1080 0 L${vx + 170} ${vy - 300} L${vx + 170} ${vy + 230} L1080 1920 Z`} fill="#33312c" stroke={INK} strokeWidth="10" />
      <path d={`M0 0 H1080 L${vx + 170} ${vy - 300} H${vx - 170} Z`} fill="#1a1917" stroke={INK} strokeWidth="10" />
      <path d={`M0 1920 H1080 L${vx + 170} ${vy + 230} H${vx - 170} Z`} fill="#4a463c" stroke={INK} strokeWidth="10" />
      {/* ubin pecah */}
      {Array.from({length: 7}, (_, i) => {
        const k = (i + 1) / 8; const y = vy + 230 + (1690 - vy) * k * k;
        return <line key={i} x1={0} y1={y} x2={1080} y2={y} stroke="#2d2a24" strokeWidth={3 + 6 * k} />;
      })}
      {[-3, -2, -1, 0, 1, 2, 3].map((d) => <line key={d} x1={vx + d * 48} y1={vy + 230} x2={540 + d * 330} y2={1920} stroke="#2d2a24" strokeWidth="5" />)}
      {/* puing & batu bata */}
      {[[200, 1650, 90], [760, 1560, 70], [420, 1420, 50], [880, 1780, 110], [600, 1300, 34]].map(([x, y, r], i) => (
        <g key={i}>
          <path d={`M${x - r} ${y} L${x - r * 0.4} ${y - r * 0.7} L${x + r * 0.5} ${y - r * 0.6} L${x + r} ${y} Z`} fill="#5a5446" stroke={INK} strokeWidth="6" />
          <rect x={x + r * 0.6} y={y - r * 0.35} width={r * 0.7} height={r * 0.35} fill="#7a3f2a" stroke={INK} strokeWidth="5" transform={`rotate(${i * 23} ${x + r} ${y})`} />
        </g>
      ))}
      {/* pintu ujung lorong berayun */}
      <rect x={vx - 110} y={vy - 230} width="220" height="460" fill="#000" stroke={INK} strokeWidth="10" />
      <g transform={`translate(${vx - 110} ${vy - 230}) skewY(${swing * 0.5}) scale(${1 - swing / 70} 1)`}>
        <rect x="0" y="0" width="220" height="460" fill="#4a2e1c" stroke={INK} strokeWidth="8" />
        <rect x="26" y="30" width="168" height="170" fill="#3a2415" stroke={INK} strokeWidth="5" />
        <rect x="26" y="250" width="168" height="170" fill="#3a2415" stroke={INK} strokeWidth="5" />
      </g>
      {/* jendela pecah di dinding kiri + cahaya oranye */}
      <path d="M90 520 L250 610 L250 900 L90 860 Z" fill="#1d2226" stroke={INK} strokeWidth="9" />
      <path d="M90 520 L170 640 L130 720" stroke="#555" strokeWidth="4" fill="none" />
      <path d="M250 640 L700 1500 L1000 1500 L250 880 Z" fill="#ffb347" opacity="0.08" />
    </svg>
  );
};
export default LorongPuing;
