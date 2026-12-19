import React from 'react';
import type {AssetProps} from '../../engine/types';

// Layar hampir hitam: siluet fasad samar, satu kotak jendela lantai dua gelap dengan pinggiran
// pantulan oranye; di 75% durasi adegan semuanya meredup lalu padam total.
const JendelaTerakhir: React.FC<AssetProps> = ({frame, durationInFrames}) => {
  const d = durationInFrames ?? 300;
  const fade = Math.max(0, Math.min(1, 1 - (frame - d * 0.75) / (d * 0.15)));
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width="1080" height="1920" fill="#020304" />
      <g opacity={fade}>
        <rect x="200" y="560" width="680" height="900" fill="#0b0e10" />
        <rect x="430" y="760" width="220" height="320" fill="#000" stroke="#ffb347" strokeOpacity="0.25" strokeWidth="6" />
        <line x1="540" y1="760" x2="540" y2="1080" stroke="#14171a" strokeWidth="8" />
      </g>
    </svg>
  );
};
export default JendelaTerakhir;
