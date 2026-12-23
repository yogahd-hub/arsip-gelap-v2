import React from 'react';
import type {AssetProps} from '../../engine/types';

// Ambang pintu sel batu di latar depan (1080x1920): dinding batu lembap dengan bukaan persegi gelap; sosok terlihat di dalam bukaan.
// Tetes air dari ambang atas, sorot senter berayun di permukaan dinding.
const Ambang: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    <defs>
      <pattern id="ad-bt" width="100" height="100" patternUnits="userSpaceOnUse"><rect width="100" height="100" fill="#3a3c3a" /><path d="M0 30 Q30 20 60 34 T100 28 M10 70 Q40 60 70 76 T100 70" stroke="#222422" strokeWidth="4" fill="none" /></pattern>
      <mask id="ad-m"><rect width="1080" height="1920" fill="#fff" /><rect x="230" y="520" width="620" height="1100" fill="#000" /></mask>
    </defs>
    <g mask="url(#ad-m)"><rect width="1080" height="1920" fill="url(#ad-bt)" /><rect width="1080" height="1920" fill="#000" opacity="0.45" /><ellipse cx={540 + Math.sin(f / 9) * 200} cy="900" rx="460" ry="420" fill="#ffe2a0" opacity="0.12" /></g>
    <rect x="230" y="520" width="620" height="1100" fill="none" stroke="#141414" strokeWidth="16" />
    <rect x="200" y="490" width="680" height="40" fill="#5a5c58" stroke="#040404" strokeWidth="6" />
    {[300, 540, 780].map((x, i) => { const p = ((f / 20) + i * 0.33) % 1; return <ellipse key={x} cx={x} cy={540 + p * 300} rx="5" ry="10" fill="#c8dce8" opacity={0.7 * (1 - p)} />; })}
  </svg>
);
export default Ambang;
