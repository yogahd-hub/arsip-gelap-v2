import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#050505';
const KAFAN = '#d6d0be', KAFAN_D = '#9a9280', WAJAH = '#8c8a86';

// Pocong di lantai sel: kafan putih kusam bernoda lumpur, tiga ikatan (kepala berjumbai, leher, kaki), wajah pucat abu,
// rongga mata hitam pekat. pose: baring (default: terbaring miring menyamping di lantai, kepala di kiri) | wajah (close-up wajah miring di lantai)
const Pocong: React.FC<AssetProps> = ({frame: f, pose}) => {
  if (pose === 'wajah') return (
    <svg width={1080} height={1100} viewBox="0 0 1080 1100">
      <g transform="rotate(-80 540 600)">
        <path d="M180 1100 Q150 620 260 380 Q360 200 540 190 Q720 200 820 380 Q930 620 900 1100 Z" fill={KAFAN} stroke={INK} strokeWidth="12" />
        <path d="M375 600 Q375 380 540 370 Q705 380 705 600 Q705 840 540 900 Q375 840 375 600 Z" fill={KAFAN_D} />
        <path d="M400 605 Q400 405 540 398 Q680 405 680 605 Q680 820 540 872 Q400 820 400 605 Z" fill={WAJAH} stroke={INK} strokeWidth="9" />
        <ellipse cx="478" cy="600" rx="62" ry="78" fill="#020202" /><ellipse cx="602" cy="600" rx="62" ry="78" fill="#020202" />
        <circle cx="490" cy="606" r="6" fill="#d0d4d0" opacity={0.5 + 0.4 * Math.sin(f / 5)} /><circle cx="590" cy="606" r="6" fill="#d0d4d0" opacity={0.5 + 0.4 * Math.sin(f / 5)} />
        <path d="M540 650 L524 728 H556 Z" fill="#3a3836" />
        <path d="M490 790 Q540 776 590 790" stroke="#140c0c" strokeWidth="10" fill="none" strokeLinecap="round" />
        <g transform="translate(540 170) scale(2)"><path d="M-36 40 Q-48 -30 -8 -70 Q0 -96 8 -70 Q48 -30 36 40 Z" fill={KAFAN} stroke={INK} strokeWidth="6" /><rect x="-46" y="28" width="92" height="24" rx="11" fill={KAFAN_D} stroke={INK} strokeWidth="5" /></g>
        <rect x="320" y="980" width="440" height="56" rx="24" fill={KAFAN_D} stroke={INK} strokeWidth="10" />
        {[[320, 820], [760, 860]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="60" ry="26" fill="#6a5034" opacity="0.5" />)}
      </g>
    </svg>
  );
  // terbaring miring: tubuh horizontal, kepala di kiri
  return (
    <svg width={1000} height={420} viewBox="0 0 1000 420">
      <ellipse cx="500" cy="400" rx="460" ry="22" fill="#000" opacity="0.5" />
      <path d="M200 120 Q300 80 700 90 Q900 95 960 140 V300 Q900 340 700 335 Q300 340 200 310 Z" fill={KAFAN} stroke={INK} strokeWidth="9" />
      <path d="M260 150 Q600 140 940 170 M260 290 Q600 300 940 280" stroke={KAFAN_D} strokeWidth="12" fill="none" />
      {[[420, 200], [680, 260], [820, 180]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="40" ry="18" fill="#6a5034" opacity="0.45" />)}
      {/* kepala */}
      <path d="M40 210 Q40 110 140 100 Q230 110 240 210 Q230 310 140 320 Q40 310 40 210 Z" fill={KAFAN} stroke={INK} strokeWidth="8" />
      <path d="M70 210 Q70 140 140 134 Q205 140 210 210 Q205 282 140 288 Q70 282 70 210 Z" fill={WAJAH} stroke={INK} strokeWidth="7" />
      <ellipse cx="120" cy="190" rx="20" ry="24" fill="#020202" /><ellipse cx="120" cy="240" rx="20" ry="24" fill="#020202" />
      <path d="M180 200 Q188 215 180 230" stroke="#140c0c" strokeWidth="6" fill="none" />
      {/* jumbai kepala di kiri */}
      <g transform="translate(16 210) rotate(-90)"><path d="M-28 34 Q-38 -24 -6 -58 Q0 -80 6 -58 Q38 -24 28 34 Z" fill={KAFAN} stroke={INK} strokeWidth="6" /><rect x="-36" y="22" width="72" height="22" rx="10" fill={KAFAN_D} stroke={INK} strokeWidth="5" /></g>
      {/* ikatan leher & kaki */}
      {[250, 900].map((x) => <g key={x}><rect x={x - 12} y="100" width="24" height="230" rx="10" fill={KAFAN_D} stroke={INK} strokeWidth="6" /><path d={`M${x} 220 l40 -18 M${x} 230 l44 16`} stroke={KAFAN_D} strokeWidth="11" strokeLinecap="round" /></g>)}
    </svg>
  );
};
export default Pocong;
