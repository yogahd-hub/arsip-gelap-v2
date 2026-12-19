import React from 'react';
import type {AssetProps} from '../../engine/types';

// Ruang gelap pekat dengan cahaya hijau pucat di tengah dan kabut tipis berputar (untuk close-up wajah).
const GelapHijau: React.FC<AssetProps> = ({frame}) => {
  const t = frame / 30;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <defs>
        <radialGradient id="ghglow" cx="0.5" cy="0.42" r="0.6">
          <stop offset="0" stopColor="#2f5a40" /><stop offset="0.5" stopColor="#0c1a12" /><stop offset="1" stopColor="#020403" />
        </radialGradient>
      </defs>
      <rect width="1080" height="1920" fill="url(#ghglow)" />
      {[0, 1, 2, 3].map((i) => (
        <ellipse key={i} cx={540 + Math.sin(t * 0.5 + i * 1.7) * 260} cy={500 + i * 330} rx={420} ry={70} fill="#9fd8a8" opacity={0.04} />
      ))}
    </svg>
  );
};
export default GelapHijau;
