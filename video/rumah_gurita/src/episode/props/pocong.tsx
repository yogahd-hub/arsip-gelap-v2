import React from 'react';
import type {AssetProps} from '../../engine/types';

// Pocong Rumah Gurita (BERGERAK). Kafan putih kusam kekuningan kena lampu jalan, ikatan kepala-leher-kaki, wajah pucat abu, rongga mata hitam.
// berdiri (400x1260): bergoyang kaku, sekali-sekali melompat kecil ke arah kamera (makin besar), ikatan kepala bergerak.
// wajah (1080x1920): wajah mendekat pelan, kepala miring sedikit, cahaya lampu berkedip di wajah.
const INK = '#04060a', KAFAN = '#dedad0', KAFAN_D = '#a6a296', WAJAH = '#aeb0ae', WAJAH_D = '#7c807e', TALI = '#8a8470';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };

const Pocong: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D);
  if (pose === 'wajah') {
    const s = 0.95 + ease(T) * 0.22; const fl = (Math.floor(f / 5) % 11 === 0) ? 0.5 : 1;
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <g transform={`translate(540 950) scale(${s}) rotate(${-6 * ease(T) + Math.sin(f / 12) * 1.5}) translate(-540 -950)`} opacity={fl}>
          <path d="M200 1920 Q150 700 330 420 Q540 260 750 420 Q930 700 880 1920 Z" fill={KAFAN} stroke={INK} strokeWidth="12" />
          <path d="M470 320 Q540 220 610 320" stroke={TALI} strokeWidth="26" fill="none" />
          <path d={`M540 270 L${508 + Math.sin(f / 6) * 8} 185 M540 270 L${574 + Math.sin(f / 6 + 1) * 8} 185`} stroke={KAFAN} strokeWidth="36" strokeLinecap="round" />
          <ellipse cx="540" cy="820" rx="230" ry="300" fill="#141820" />
          <ellipse cx="540" cy="830" rx="196" ry="266" fill={WAJAH} stroke={INK} strokeWidth="8" />
          <path d="M360 950 Q540 1120 720 950 Q680 1080 540 1095 Q400 1080 360 950 Z" fill={WAJAH_D} />
          <ellipse cx="465" cy="790" rx="64" ry="76" fill="#020202" /><ellipse cx="615" cy="790" rx="64" ry="76" fill="#020202" />
          <path d="M540 850 L526 930 L554 930" stroke={WAJAH_D} strokeWidth="7" fill="none" />
          <path d="M480 1000 Q540 985 600 1000" stroke="#151515" strokeWidth="10" fill="none" />
          <path d="M260 1230 Q540 1300 820 1230" stroke={TALI} strokeWidth="28" fill="none" />
        </g>
      </svg>
    );
  }
  const P = 75; const p = (f % P) / P; const hop = p < 0.22 ? Math.sin((p / 0.22) * Math.PI) * 55 : 0;
  const sq = p >= 0.22 && p < 0.3 ? 1 - Math.sin(((p - 0.22) / 0.08) * Math.PI) * 0.06 : 1;
  const s = Math.min(1.18, 1 + Math.floor(f / P) * 0.04); const sway = Math.sin(f / 10) * 3;
  return (
    <svg width={400} height={1260} viewBox="0 0 400 1260">
      <ellipse cx="200" cy="1250" rx={110 - hop} ry="12" fill="#000" opacity="0.5" />
      <g transform={`translate(200 1250) scale(${s * (2 - sq)} ${s * sq}) translate(-200 -1250) translate(0 ${-hop}) rotate(${sway} 200 1250)`}>
        <path d="M200 80 Q60 100 70 330 Q50 760 90 1110 Q110 1230 200 1240 Q290 1230 310 1110 Q350 760 330 330 Q340 100 200 80 Z" fill={KAFAN} stroke={INK} strokeWidth="8" />
        <path d="M100 350 Q200 375 300 350 M105 1100 Q200 1125 295 1100" stroke={TALI} strokeWidth="14" fill="none" />
        <path d="M200 360 Q190 700 200 1100" stroke={KAFAN_D} strokeWidth="6" fill="none" />
        <path d={`M200 60 L${174 + Math.sin(f / 5) * 8} 10 M200 60 L${228 + Math.sin(f / 5 + 1) * 8} 10`} stroke={KAFAN} strokeWidth="22" strokeLinecap="round" />
        <path d="M155 90 Q200 54 245 90" stroke={TALI} strokeWidth="14" fill="none" />
        <ellipse cx="200" cy="210" rx="72" ry="92" fill="#141820" />
        <ellipse cx="200" cy="216" rx="60" ry="80" fill={WAJAH} stroke={INK} strokeWidth="5" />
        <ellipse cx="177" cy="205" rx="18" ry="22" fill="#020202" /><ellipse cx="224" cy="205" rx="18" ry="22" fill="#020202" />
        <path d="M182 262 Q200 256 218 262" stroke="#151515" strokeWidth="5" fill="none" />
      </g>
    </svg>
  );
};
export default Pocong;
