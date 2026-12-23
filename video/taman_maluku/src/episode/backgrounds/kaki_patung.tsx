import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#1a1412';

// Hampir hitam: hanya bagian bawah patung (ujung jubah perunggu + dua sepatu) di atas dudukan batu,
// disinari tipis dari bawah, lalu memudar padam total. pose 'nyala' = tidak padam (untuk sampul).
const KakiPatung: React.FC<AssetProps> = ({frame, durationInFrames, pose}) => {
  const t = frame / Math.max(1, durationInFrames);
  const vis = pose === 'nyala' ? 1 : t < 0.78 ? 1 : Math.max(0, 1 - (t - 0.78) * 6);
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width="1080" height="1920" fill="#020203" />
      <g opacity={vis}>
        <ellipse cx="540" cy="1250" rx="420" ry="200" fill="#ffcf5a" opacity="0.06" />
        {/* jubah */}
        <path d="M330 600 Q320 900 300 1150 H780 Q760 900 750 600 Z" fill="#3a4a3e" stroke={INK} strokeWidth="10" />
        <path d="M540 600 V1150 M420 620 Q400 900 390 1150" stroke="#151c17" strokeWidth="12" fill="none" />
        {/* sepatu */}
        <path d="M360 1150 Q350 1210 420 1215 H520 V1150 Z" fill="#2c362e" stroke={INK} strokeWidth="9" />
        <path d="M560 1150 V1215 H660 Q730 1210 720 1150 Z" fill="#2c362e" stroke={INK} strokeWidth="9" />
        {/* dudukan */}
        <rect x="200" y="1215" width="680" height="50" fill="#3a3834" stroke={INK} strokeWidth="9" />
        <rect x="240" y="1265" width="600" height="400" fill="#2c2a26" stroke={INK} strokeWidth="9" />
        <path d="M330 700 Q325 900 315 1100" stroke="#5a7058" strokeWidth="8" fill="none" opacity="0.4" />
        
      </g>
    </svg>
  );
};
export default KakiPatung;
