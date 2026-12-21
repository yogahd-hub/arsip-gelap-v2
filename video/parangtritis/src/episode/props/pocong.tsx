import React from 'react';
import type {AssetProps} from '../../engine/types';

// Pocong Parangtritis (BERGERAK). Kafan putih kusam berpasir, ikatan kepala-leher-kaki, wajah pucat abu, rongga mata hitam.
// berdiri (400x1260): bergoyang kaku kiri-kanan seperti tertiup, sekali-sekali melompat kecil mendekat, ujung ikatan kepala berkibar.
// wajah (1080x1920): wajah mendekat dari kabut, kepala pelan miring.
const INK = '#040608', KAFAN = '#d6d8d4', KAFAN_D = '#9ea2a0', WAJAH = '#a8aeb2', WAJAH_D = '#7a8086', TALI = '#8a8470';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };

const Pocong: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D);
  if (pose === 'wajah') {
    const s = 0.92 + ease(T) * 0.26;
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <g transform={`translate(540 950) scale(${s}) rotate(${7 * ease(T) + Math.sin(f / 12) * 1.5}) translate(-540 -950)`} opacity={0.6 + ease(T * 3) * 0.4}>
          <path d="M200 1920 Q150 700 330 420 Q540 260 750 420 Q930 700 880 1920 Z" fill={KAFAN} stroke={INK} strokeWidth="12" />
          <path d="M470 320 Q540 220 610 320" stroke={TALI} strokeWidth="26" fill="none" />
          <path d={`M540 270 L${505 + Math.sin(f / 3) * 14} 180 M540 270 L${578 + Math.sin(f / 3 + 1) * 14} 180`} stroke={KAFAN} strokeWidth="36" strokeLinecap="round" />
          <ellipse cx="540" cy="820" rx="230" ry="300" fill="#141820" />
          <ellipse cx="540" cy="830" rx="196" ry="266" fill={WAJAH} stroke={INK} strokeWidth="8" />
          <path d="M360 950 Q540 1120 720 950 Q680 1080 540 1095 Q400 1080 360 950 Z" fill={WAJAH_D} />
          <ellipse cx="465" cy="790" rx="64" ry="76" fill="#020202" /><ellipse cx="615" cy="790" rx="64" ry="76" fill="#020202" />
          <path d="M540 850 L526 930 L554 930" stroke={WAJAH_D} strokeWidth="7" fill="none" />
          <path d="M480 1000 Q540 985 600 1000" stroke="#151515" strokeWidth="10" fill="none" />
          <path d="M260 1230 Q540 1300 820 1230" stroke={TALI} strokeWidth="28" fill="none" />
          {Array.from({length: 8}, (_, i) => <circle key={i} cx={300 + i * 70} cy={1400 + (i % 3) * 60} r="5" fill="#5a5040" opacity="0.5" />)}
        </g>
      </svg>
    );
  }
  const P = 80; const p = (f % P) / P; const hop = p < 0.22 ? Math.sin((p / 0.22) * Math.PI) * 55 : 0;
  const sway = Math.sin(f / 10) * 4; const s = 1 + Math.floor(f / P) * 0.035;
  return (
    <svg width={400} height={1260} viewBox="0 0 400 1260">
      <ellipse cx="200" cy="1250" rx={110 - hop} ry="12" fill="#000" opacity="0.5" />
      <g transform={`translate(200 1250) scale(${Math.min(1.15, s)}) translate(-200 -1250) translate(0 ${-hop}) rotate(${sway} 200 1250)`}>
        <path d="M200 80 Q60 100 70 330 Q50 760 90 1110 Q110 1230 200 1240 Q290 1230 310 1110 Q350 760 330 330 Q340 100 200 80 Z" fill={KAFAN} stroke={INK} strokeWidth="8" />
        <path d="M100 350 Q200 375 300 350 M105 1100 Q200 1125 295 1100" stroke={TALI} strokeWidth="14" fill="none" />
        <path d="M200 360 Q190 700 200 1100" stroke={KAFAN_D} strokeWidth="6" fill="none" />
        <path d={`M200 60 L${172 + Math.sin(f / 3) * 12} 10 M200 60 L${232 + Math.sin(f / 3 + 1) * 12} 10`} stroke={KAFAN} strokeWidth="22" strokeLinecap="round" />
        <path d="M155 90 Q200 54 245 90" stroke={TALI} strokeWidth="14" fill="none" />
        <ellipse cx="200" cy="210" rx="72" ry="92" fill="#141820" />
        <ellipse cx="200" cy="216" rx="60" ry="80" fill={WAJAH} stroke={INK} strokeWidth="5" />
        <ellipse cx="177" cy="205" rx="18" ry="22" fill="#020202" /><ellipse cx="224" cy="205" rx="18" ry="22" fill="#020202" />
        <path d="M182 262 Q200 256 218 262" stroke="#151515" strokeWidth="5" fill="none" />
        {[0, 1].map((i) => <ellipse key={i} cx={150 + i * 100} cy={950 + i * 120} rx="34" ry="18" fill="#5a5040" opacity="0.4" />)}
      </g>
    </svg>
  );
};
export default Pocong;
