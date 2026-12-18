import React from 'react';
import type {AssetProps} from '../../engine/types';

// Seprai putih kusut dari dekat, cahaya pagi pucat dari kiri atas (dingin, kebiruan).
const SepraiPagi: React.FC<AssetProps> = ({frame}) => {
  const drift = Math.sin(frame / 40) * 10;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <defs>
        <linearGradient id="sp-light" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor="#eef2f8" />
          <stop offset="0.55" stopColor="#c9cfdc" />
          <stop offset="1" stopColor="#8d93a6" />
        </linearGradient>
      </defs>
      <rect width="1080" height="1920" fill="url(#sp-light)" />
      {/* lipatan seprai */}
      {[[-60, 300, 1140, 520], [-80, 900, 1160, 760], [-40, 1400, 1100, 1700], [100, -40, 700, 400]].map(([x1, y1, x2, y2], i) => (
        <path key={i} d={`M${x1} ${y1} Q540 ${(y1 + y2) / 2 + (i % 2 ? 90 : -90)} ${x2} ${y2}`} stroke="#a4abbd" strokeWidth={26 - i * 3} fill="none" strokeLinecap="round" opacity="0.7" />
      ))}
      {[[200, 1100], [780, 1250], [400, 1650], [880, 520]].map(([x, y], i) => (
        <path key={i} d={`M${x} ${y} q80 -30 160 10`} stroke="#b3b9c9" strokeWidth="10" fill="none" strokeLinecap="round" />
      ))}
      {/* berkas cahaya jendela */}
      <path d={`M${-100 + drift} 0 L${380 + drift} 0 L${820 + drift} 1920 L${300 + drift} 1920 Z`} fill="#ffffff" opacity="0.12" />
      <rect width="1080" height="1920" fill="#4a5470" opacity="0.15" />
    </svg>
  );
};
export default SepraiPagi;
