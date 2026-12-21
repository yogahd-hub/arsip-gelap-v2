import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#060606';
const KAFAN = '#d8d2c0', KAFAN_D = '#9c9482', WAJAH = '#8a8884';

// Pocong: jasad terbungkus kain kafan putih kusam bernoda tanah, tiga ikatan tali (atas kepala dengan jumbai, leher, kaki),
// wajah pucat abu-abu kebiruan, rongga mata hitam pekat, berdiri mematung sedikit miring.
// pose: berdiri (default) | wajah (close-up)
const Pocong: React.FC<AssetProps> = ({frame: f, pose}) => {
  const tilt = Math.sin(f / 40) * 1.5;
  if (pose === 'wajah') return (
    <svg width={1080} height={1500} viewBox="0 0 1080 1500">
      <path d="M180 1500 Q140 760 260 420 Q360 200 540 190 Q720 200 820 420 Q940 760 900 1500 Z" fill={KAFAN} stroke={INK} strokeWidth="12" />
      {[[320, 760], [760, 980], [460, 1300], [700, 600]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="60" ry="28" fill="#7a6a4a" opacity="0.5" />)}
      <path d="M280 560 Q320 960 300 1500 M800 560 Q760 960 780 1500" stroke={KAFAN_D} strokeWidth="20" fill="none" />
      <path d="M370 610 Q370 380 540 370 Q710 380 710 610 Q710 860 540 920 Q370 860 370 610 Z" fill={KAFAN_D} />
      <path d="M395 615 Q395 410 540 400 Q685 410 685 615 Q685 840 540 892 Q395 840 395 615 Z" fill={WAJAH} stroke={INK} strokeWidth="9" />
      <ellipse cx="478" cy="610" rx="60" ry="74" fill="#030303" /><ellipse cx="602" cy="610" rx="60" ry="74" fill="#030303" />
      <circle cx="486" cy="616" r="6" fill="#c8d0cc" opacity={0.5 + 0.4 * Math.sin(f / 5)} /><circle cx="594" cy="616" r="6" fill="#c8d0cc" opacity={0.5 + 0.4 * Math.sin(f / 5)} />
      <path d="M540 660 L524 740 H556 Z" fill="#3a3836" />
      <path d="M486 800 Q540 784 594 800 Q568 836 540 838 Q512 836 486 800 Z" fill="#141010" />
      <path d="M420 520 Q478 480 520 520 M560 520 Q602 480 660 520" stroke="#54524e" strokeWidth="10" fill="none" />
      <g transform="translate(540 170) scale(2)">
        <path d="M-40 40 Q-50 -20 -10 -60 Q0 -90 10 -60 Q50 -20 40 40 Z" fill={KAFAN} stroke={INK} strokeWidth="6" />
        <rect x="-48" y="28" width="96" height="26" rx="12" fill={KAFAN_D} stroke={INK} strokeWidth="5" />
      </g>
      <rect x="320" y="1000" width="440" height="60" rx="24" fill={KAFAN_D} stroke={INK} strokeWidth="10" />
      <path d="M520 1040 l-40 110 M560 1040 l40 120" stroke={KAFAN_D} strokeWidth="26" strokeLinecap="round" />
    </svg>
  );
  return (
    <svg width={400} height={1200} viewBox="0 0 400 1200">
      <ellipse cx="210" cy="1185" rx="120" ry="12" fill="#000" opacity="0.5" />
      <g transform={`rotate(${tilt + 3} 210 1150)`}>
        <path d="M120 230 Q90 300 100 700 Q100 1000 130 1160 H290 Q320 1000 320 700 Q330 300 300 230 Q210 170 120 230 Z" fill={KAFAN} stroke={INK} strokeWidth="9" />
        <path d="M150 300 Q140 700 160 1150 M270 300 Q280 700 260 1150" stroke={KAFAN_D} strokeWidth="12" fill="none" />
        {[[180, 600], [260, 850], [170, 1000], [240, 450]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="30" ry="16" fill="#7a6a4a" opacity="0.5" />)}
        <path d="M150 210 Q150 110 210 105 Q270 110 270 210 Q270 290 210 305 Q150 290 150 210 Z" fill={WAJAH} stroke={INK} strokeWidth="8" />
        <ellipse cx="188" cy="205" rx="18" ry="24" fill="#030303" /><ellipse cx="232" cy="205" rx="18" ry="24" fill="#030303" />
        <path d="M195 268 Q210 262 225 268" stroke="#141010" strokeWidth="6" fill="none" />
        <path d="M130 200 Q130 80 210 70 Q290 80 290 200 Q280 120 210 112 Q140 120 130 200 Z" fill={KAFAN} stroke={INK} strokeWidth="6" />
        <g transform="translate(210 50)"><path d="M-30 30 Q-38 -16 -8 -46 Q0 -68 8 -46 Q38 -16 30 30 Z" fill={KAFAN} stroke={INK} strokeWidth="6" /><rect x="-36" y="20" width="72" height="22" rx="10" fill={KAFAN_D} stroke={INK} strokeWidth="5" /></g>
        {[330, 1090].map((y) => <g key={y}><rect x="115" y={y - 12} width="190" height="24" rx="10" fill={KAFAN_D} stroke={INK} strokeWidth="6" /><path d={`M200 ${y} l-18 40 M220 ${y} l16 44`} stroke={KAFAN_D} strokeWidth="11" strokeLinecap="round" /></g>)}
      </g>
    </svg>
  );
};
export default Pocong;
