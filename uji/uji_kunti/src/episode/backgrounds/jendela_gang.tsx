import React from 'react';
import type {AssetProps} from '../../engine/types';

// POV dari dalam kamar gelap, mengintip lewat celah gorden: gang sempit, dinding kiri-kanan menyempit
// ke titik hilang (560, 980), lampu jalan kuning. pose: jauh (default) | kaca (dekat ke kaca, luar gelap)
const INK = '#0a0a0c';
const JendelaGang: React.FC<AssetProps> = ({frame, pose = 'jauh'}) => {
  const t = frame / 30;
  const flick = Math.sin(t * 23) > 0.92 ? 0.35 : 1;
  if (pose === 'kaca') {
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <defs>
          <radialGradient id="jgk" cx="0.5" cy="0.4" r="0.7"><stop offset="0" stopColor="#24332e" /><stop offset="1" stopColor="#050708" /></radialGradient>
        </defs>
        <rect width="1080" height="1920" fill="url(#jgk)" />
        <circle cx="880" cy="260" r="90" fill="#f0c85a" opacity={0.18 * flick} />
        {/* bingkai kayu jendela */}
        <rect x="0" y="0" width="1080" height="70" fill="#3a2418" stroke={INK} strokeWidth="10" />
        <rect x="0" y="1780" width="1080" height="140" fill="#3a2418" stroke={INK} strokeWidth="10" />
        <rect x="0" y="0" width="70" height="1920" fill="#3a2418" stroke={INK} strokeWidth="10" />
        <rect x="1010" y="0" width="70" height="1920" fill="#3a2418" stroke={INK} strokeWidth="10" />
      </svg>
    );
  }
  const vx = 560, vy = 980;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width="1080" height="1920" fill="#060809" />
      {/* langit sempit */}
      <path d={`M300 0 L${vx - 40} ${vy - 300} L${vx + 40} ${vy - 300} L780 0 Z`} fill="#13221c" />
      {/* dinding gang kiri & kanan */}
      <path d={`M240 0 L${vx - 40} ${vy - 300} L${vx - 40} ${vy + 120} L240 1920 Z`} fill="#2a2d27" stroke={INK} strokeWidth="8" />
      <path d={`M840 0 L${vx + 40} ${vy - 300} L${vx + 40} ${vy + 120} L840 1920 Z`} fill="#22251f" stroke={INK} strokeWidth="8" />
      {[0.25, 0.5, 0.75].map((k, i) => (
        <g key={i}>
          <line x1={240 + (vx - 280) * k} y1={(vy - 300) * k} x2={240 + (vx - 280) * k} y2={1920 - (1920 - vy - 120) * k} stroke="#171a15" strokeWidth="5" />
          <line x1={840 - (840 - vx - 40) * k} y1={(vy - 300) * k} x2={840 - (840 - vx - 40) * k} y2={1920 - (1920 - vy - 120) * k} stroke="#141611" strokeWidth="5" />
        </g>
      ))}
      {/* jalan gang */}
      <path d={`M240 1920 L${vx - 40} ${vy + 120} L${vx + 40} ${vy + 120} L840 1920 Z`} fill="#1e1f1b" />
      {/* lampu jalan kuning di ujung, sorot ke bawah */}
      <line x1={vx + 90} y1={vy - 260} x2={vx + 90} y2={vy + 110} stroke="#111" strokeWidth="8" />
      <path d={`M${vx + 90} ${vy - 250} L${vx + 30} ${vy - 250}`} stroke="#111" strokeWidth="8" />
      <circle cx={vx + 30} cy={vy - 240} r="14" fill="#ffd96a" opacity={flick} />
      <path d={`M${vx + 30} ${vy - 236} L${vx - 110} ${vy + 120} L${vx + 150} ${vy + 120} Z`} fill="#ffd25a" opacity={0.16 * flick} />
      <circle cx={vx + 30} cy={vy - 240} r="70" fill="#ffd25a" opacity={0.15 * flick} />
      {/* kamar gelap + gorden di kiri & kanan, celah di tengah */}
      <path d={`M0 0 H${400 + Math.sin(t * 0.7) * 6} Q${370} 600 ${420 + Math.sin(t * 0.9) * 8} 1920 H0 Z`} fill="#2b1414" stroke={INK} strokeWidth="10" />
      <path d={`M1080 0 H${700 + Math.sin(t * 0.8) * 6} Q${740} 700 ${690 + Math.sin(t) * 8} 1920 H1080 Z`} fill="#2b1414" stroke={INK} strokeWidth="10" />
      {[80, 180, 290].map((x, i) => <path key={i} d={`M${x} 0 Q${x - 20} 900 ${x + 10} 1920`} stroke="#1a0b0b" strokeWidth="14" fill="none" />)}
      {[1000, 900, 800].map((x, i) => <path key={i} d={`M${x} 0 Q${x + 20} 900 ${x - 10} 1920`} stroke="#1a0b0b" strokeWidth="14" fill="none" />)}
      {/* kusen jendela bawah */}
      <rect x="0" y="1760" width="1080" height="160" fill="#24160f" stroke={INK} strokeWidth="10" />
    </svg>
  );
};
export default JendelaGang;
