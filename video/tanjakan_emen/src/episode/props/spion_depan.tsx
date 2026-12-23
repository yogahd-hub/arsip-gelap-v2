import React from 'react';
import type {AssetProps} from '../../engine/types';

// Bingkai spion samping kiri di latar depan (1080x1920): bodi pintu & rumah spion hitam, kaca spion berembun (bayangan di belakangnya terlihat lewat
// lubang kaca), tetes embun turun, getar kecil kendaraan melaju.
const Spion: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    <defs>
      <mask id="sp-m"><rect width="1080" height="1920" fill="#fff" /><ellipse cx="560" cy="1050" rx="420" ry="560" fill="#000" /></mask>
      <filter id="sp-bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10" /></filter>
    </defs>
    <g transform={`translate(${Math.sin(f * 2.2) * 3} ${Math.sin(f * 1.7) * 3})`}>
      <g mask="url(#sp-m)"><rect width="1080" height="1920" fill="#0c0e12" /><rect x="0" y="1500" width="1080" height="420" fill="#1a1c22" /><path d="M1080 1300 L700 1920 L1080 1920 Z" fill="#a8acb0" stroke="#05060a" strokeWidth="8" /></g>
      <ellipse cx="560" cy="1050" rx="420" ry="560" fill="none" stroke="#0a0a0c" strokeWidth="70" />
      <ellipse cx="560" cy="1050" rx="380" ry="520" fill="#c8d4dc" opacity="0.18" filter="url(#sp-bl)" />
      {Array.from({length: 30}, (_, i) => <circle key={i} cx={260 + (i * 61) % 600} cy={620 + (i * 89) % 860} r={3 + (i % 3) * 2} fill="#e8eef4" opacity="0.45" />)}
      {[0, 1, 2].map((i) => { const p = ((f / 30) + i / 3) % 1; return <path key={'t' + i} d={`M${400 + i * 140} ${600 + p * 900} v40`} stroke="#e8eef4" strokeWidth="5" opacity={0.6 * (1 - p)} />; })}
      <path d="M560 1610 L600 1920 L760 1920 L700 1600 Z" fill="#0a0a0c" />
    </g>
  </svg>
);
export default Spion;
