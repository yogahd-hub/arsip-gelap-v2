import React from 'react';
import type {AssetProps} from '../../engine/types';

// Pocong: kain kafan putih kusam bernoda, ikatan tali di atas kepala, leher dan kaki; wajah pucat abu, rongga mata hitam.
// Tanpa latar sendiri. pose: berdiri (default, 380x1200) | wajah (close-up 1080x1300)
const INK = '#050505', KAFAN = '#d4d2c4', KAFAN_D = '#9a9888', WAJAH = '#a8aca4', WAJAH_D = '#787c74', TALI = '#8a8270';

const Pocong: React.FC<AssetProps> = ({frame: f, pose}) => {
  const bob = Math.sin(f / 18) * 4;
  if (pose === 'wajah') return (
    <svg width={1080} height={1300} viewBox="0 0 1080 1300">
      <path d="M180 1300 Q140 500 320 220 Q540 60 760 220 Q940 500 900 1300 Z" fill={KAFAN} stroke={INK} strokeWidth="12" />
      <path d="M320 220 Q540 60 760 220 L700 170 Q540 90 380 170 Z" fill={KAFAN_D} />
      {/* ikatan atas kepala */}
      <path d="M470 120 Q540 20 610 120" stroke={TALI} strokeWidth="26" fill="none" />
      <path d="M540 60 L520 -10 M540 60 L570 -10" stroke={KAFAN} strokeWidth="36" strokeLinecap="round" />
      {/* bukaan wajah */}
      <ellipse cx="540" cy="620" rx="260" ry="320" fill="#1a1c1a" />
      <ellipse cx="540" cy="630" rx="220" ry="290" fill={WAJAH} stroke={INK} strokeWidth="8" />
      <path d="M340 760 Q540 960 740 760 Q700 900 540 920 Q380 900 340 760 Z" fill={WAJAH_D} />
      {/* rongga mata hitam */}
      <ellipse cx="455" cy="580" rx="70" ry="80" fill="#050505" /><ellipse cx="625" cy="580" rx="70" ry="80" fill="#050505" />
      <circle cx="455" cy="590" r="6" fill="#c8c8c0" opacity="0.6" /><circle cx="625" cy="590" r="6" fill="#c8c8c0" opacity="0.6" />
      <path d="M540 640 L525 730 L555 730" stroke={WAJAH_D} strokeWidth="8" fill="none" />
      <path d="M470 810 Q540 790 610 810" stroke="#1a1a1a" strokeWidth="12" fill="none" />
      {/* tali leher */}
      <path d="M260 1060 Q540 1120 820 1060" stroke={TALI} strokeWidth="30" fill="none" />
      {[0, 1, 2].map((i) => <path key={i} d={`M${300 + i * 200} 400 Q${320 + i * 200} 900 ${290 + i * 220} 1300`} stroke={KAFAN_D} strokeWidth="6" fill="none" opacity="0.5" />)}
      <ellipse cx="300" cy="1200" rx="60" ry="30" fill="#6a5a40" opacity="0.4" />
    </svg>
  );
  return (
    <svg width={380} height={1200} viewBox="0 0 380 1200">
      <g transform={`translate(0 ${bob})`}>
        <path d="M190 40 L170 -0 M190 40 L215 0" stroke={KAFAN} strokeWidth="22" strokeLinecap="round" />
        <path d="M190 60 Q60 80 70 300 Q50 700 90 1060 Q110 1170 190 1180 Q270 1170 290 1060 Q330 700 310 300 Q320 80 190 60 Z" fill={KAFAN} stroke={INK} strokeWidth="8" />
        <path d="M150 70 Q190 40 230 70" stroke={TALI} strokeWidth="14" fill="none" />
        <ellipse cx="190" cy="190" rx="70" ry="88" fill="#1a1c1a" />
        <ellipse cx="190" cy="196" rx="58" ry="76" fill={WAJAH} stroke={INK} strokeWidth="5" />
        <ellipse cx="168" cy="186" rx="18" ry="22" fill="#050505" /><ellipse cx="214" cy="186" rx="18" ry="22" fill="#050505" />
        <path d="M172 240 Q190 234 208 240" stroke="#1a1a1a" strokeWidth="5" fill="none" />
        <path d="M95 320 Q190 345 285 320" stroke={TALI} strokeWidth="14" fill="none" />
        <path d="M100 1040 Q190 1065 280 1040" stroke={TALI} strokeWidth="14" fill="none" />
        <path d="M190 330 Q180 700 190 1040" stroke={KAFAN_D} strokeWidth="6" fill="none" />
        <path d="M130 400 Q110 700 125 1000" stroke={KAFAN_D} strokeWidth="5" fill="none" />
        {[0, 1].map((i) => <ellipse key={i} cx={140 + i * 100} cy={900 + i * 120} rx="34" ry="18" fill="#6a5a40" opacity="0.45" />)}
      </g>
    </svg>
  );
};
export default Pocong;
