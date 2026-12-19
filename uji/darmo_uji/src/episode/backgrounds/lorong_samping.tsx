import React from 'react';
import type {AssetProps} from '../../engine/types';

// Shot simetris lurus ke lorong samping rumah: dua dinding tinggi kiri-kanan, lantai tanah & ilalang,
// ujung lorong gelap gulita tanpa lampu. Hanya sisa cahaya oranye di depan.
const INK = '#08090b';
const LorongSamping: React.FC<AssetProps> = ({frame}) => {
  const vx = 540, vy = 960;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <defs>
        <radialGradient id="lsd" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#000" /><stop offset="1" stopColor="#000" stopOpacity="0" /></radialGradient>
      </defs>
      <rect width="1080" height="1920" fill="#0c1215" />
      <path d={`M320 0 L${vx - 60} ${vy - 260} L${vx + 60} ${vy - 260} L760 0 Z`} fill="#141e22" />
      <path d={`M0 0 L320 0 L${vx - 60} ${vy - 260} L${vx - 60} ${vy + 140} L0 1920 Z`} fill="#3a3933" stroke={INK} strokeWidth="10" />
      <path d={`M1080 0 L760 0 L${vx + 60} ${vy - 260} L${vx + 60} ${vy + 140} L1080 1920 Z`} fill="#34332d" stroke={INK} strokeWidth="10" />
      {[0.3, 0.55, 0.75, 0.9].map((k, i) => (
        <g key={i}>
          <line x1={320 * (1 - k) + (vx - 60) * k} y1={(vy - 260) * k} x2={(vx - 60) * k} y2={1920 - (1920 - vy - 140) * k} stroke="#26251f" strokeWidth="6" />
          <line x1={760 * (1 - k) + (vx + 60) * k} y1={(vy - 260) * k} x2={1080 - (1080 - vx - 60) * k} y2={1920 - (1920 - vy - 140) * k} stroke="#22211c" strokeWidth="6" />
        </g>
      ))}
      <path d={`M0 1920 L${vx - 60} ${vy + 140} L${vx + 60} ${vy + 140} L1080 1920 Z`} fill="#1a1f18" />
      {Array.from({length: 40}, (_, i) => {
        const x = (i * 131) % 1080; const y = 1300 + ((i * 97) % 600);
        return <path key={i} d={`M${x} ${y} q${Math.sin(frame / 25 + i) * 6} -50 ${(i % 2 ? 10 : -10)} -90`} stroke="#223022" strokeWidth="7" fill="none" />;
      })}
      <circle cx={vx} cy={vy - 40} r="360" fill="url(#lsd)" />
      <path d="M0 1920 L0 1500 L1080 1500 L1080 1920 Z" fill="#ffb347" opacity="0.05" />
    </svg>
  );
};
export default LorongSamping;
