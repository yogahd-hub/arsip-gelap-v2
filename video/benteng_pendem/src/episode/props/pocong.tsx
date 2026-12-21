import React from 'react';
import type {AssetProps} from '../../engine/types';

// Pocong Benteng Pendem (BERGERAK). Kafan putih kusam bernoda tanah, tiga ikatan (kepala, leher, kaki), wajah pucat abu, rongga mata hitam.
// berdiri (400x1260): melompat kecil di tempat sekali-sekali (mendarat memadat), kepala pelan memiring ke arah cahaya, ujung kafan berkibar.
// wajah (1080x1920): wajah mendekat pelan ke cahaya senter, kepala sedikit miring.
const INK = '#040505', KAFAN = '#d4d6d0', KAFAN_D = '#9a9e98', WAJAH = '#a6acaa', WAJAH_D = '#787e7c', TALI = '#8a8270';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };

const Pocong: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D);
  if (pose === 'wajah') {
    const s = 1 + ease(T) * 0.2;
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <g transform={`translate(540 950) scale(${s}) rotate(${-6 * ease(T) + Math.sin(f / 12) * 1.5}) translate(-540 -950)`}>
          <path d="M200 1920 Q150 700 330 420 Q540 260 750 420 Q930 700 880 1920 Z" fill={KAFAN} stroke={INK} strokeWidth="12" />
          <path d="M470 320 Q540 220 610 320" stroke={TALI} strokeWidth="26" fill="none" />
          <path d="M540 270 L512 190 M540 270 L572 190" stroke={KAFAN} strokeWidth="36" strokeLinecap="round" />
          <ellipse cx="540" cy="820" rx="230" ry="300" fill="#141816" />
          <ellipse cx="540" cy="830" rx="196" ry="266" fill={WAJAH} stroke={INK} strokeWidth="8" />
          <path d="M360 950 Q540 1120 720 950 Q680 1080 540 1095 Q400 1080 360 950 Z" fill={WAJAH_D} />
          <ellipse cx="465" cy="790" rx="64" ry="74" fill="#020202" /><ellipse cx="615" cy="790" rx="64" ry="74" fill="#020202" />
          <circle cx="465" cy="800" r="5" fill="#c8ccc8" opacity="0.6" /><circle cx="615" cy="800" r="5" fill="#c8ccc8" opacity="0.6" />
          <path d="M540 850 L526 930 L554 930" stroke={WAJAH_D} strokeWidth="7" fill="none" />
          <path d="M480 1000 Q540 985 600 1000" stroke="#151515" strokeWidth="10" fill="none" />
          <path d="M260 1230 Q540 1300 820 1230" stroke={TALI} strokeWidth="28" fill="none" />
          <ellipse cx="330" cy="1500" rx="70" ry="34" fill="#5a5040" opacity="0.4" />
        </g>
      </svg>
    );
  }
  const P = 70; const p = (f % P) / P; const hop = p < 0.25 ? Math.sin((p / 0.25) * Math.PI) * 60 : 0;
  const squash = p >= 0.25 && p < 0.33 ? 1 - Math.sin(((p - 0.25) / 0.08) * Math.PI) * 0.06 : 1;
  const tilt = -10 * ease(T) + Math.sin(f / 16) * 2;
  return (
    <svg width={400} height={1260} viewBox="0 0 400 1260">
      <ellipse cx="200" cy="1250" rx={110 - hop} ry="12" fill="#000" opacity="0.5" />
      <g transform={`translate(0 ${-hop}) translate(200 1250) scale(${2 - squash} ${squash}) translate(-200 -1250)`}>
        <path d={`M200 80 Q60 100 70 330 Q50 760 90 1110 Q110 1230 200 1240 Q290 1230 310 1110 Q350 760 330 330 Q340 100 200 80 Z`} fill={KAFAN} stroke={INK} strokeWidth="8" />
        <path d={`M120 1200 l${-10 + Math.sin(f / 5) * 6} 40 M280 1200 l${10 + Math.sin(f / 6) * 6} 40`} stroke={KAFAN} strokeWidth="18" strokeLinecap="round" />
        <path d="M100 350 Q200 375 300 350 M105 1100 Q200 1125 295 1100" stroke={TALI} strokeWidth="14" fill="none" />
        <path d="M200 360 Q190 700 200 1100" stroke={KAFAN_D} strokeWidth="6" fill="none" />
        {[0, 1].map((i) => <ellipse key={i} cx={150 + i * 100} cy={900 + i * 120} rx="34" ry="18" fill="#5a5040" opacity="0.45" />)}
        <g transform={`rotate(${tilt} 200 330)`}>
          <path d="M200 60 L178 14 M200 60 L226 14" stroke={KAFAN} strokeWidth="22" strokeLinecap="round" />
          <path d="M155 90 Q200 54 245 90" stroke={TALI} strokeWidth="14" fill="none" />
          <ellipse cx="200" cy="210" rx="72" ry="92" fill="#141816" />
          <ellipse cx="200" cy="216" rx="60" ry="80" fill={WAJAH} stroke={INK} strokeWidth="5" />
          <ellipse cx="177" cy="205" rx="18" ry="22" fill="#020202" /><ellipse cx="224" cy="205" rx="18" ry="22" fill="#020202" />
          <path d="M182 262 Q200 256 218 262" stroke="#151515" strokeWidth="5" fill="none" />
        </g>
      </g>
    </svg>
  );
};
export default Pocong;
