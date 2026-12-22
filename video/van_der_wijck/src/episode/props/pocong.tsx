import React from 'react';
import type {AssetProps} from '../../engine/types';

// Pocong Van Der Wijck (BERGERAK). Kafan putih kusam berdebu bata, ikatan kepala-leher-kaki, wajah pucat abu, rongga mata hitam.
// belakang (400x1260): tampak BELAKANG menghadap dinding bata (tanpa wajah, simpul ikatan di belakang kepala), bergoyang kaku, kepala pelan berputar sedikit ke samping.
// wajah (1080x1920): wajah berputar dari menyamping ke arah tangga/kamera dan mendekat pelan.
const INK = '#060404', KAFAN = '#dad8d0', KAFAN_D = '#a29e94', WAJAH = '#aeb0ae', WAJAH_D = '#7c807e', TALI = '#8a8470';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };

const Pocong: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D);
  if (pose === 'wajah') {
    const turn = 1 - ease(T / 0.5); const s = 0.95 + ease(T) * 0.2;
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <g transform={`translate(${-turn * 140} 0) translate(540 950) scale(${s}) translate(-540 -950)`}>
          <path d="M200 1920 Q150 700 330 420 Q540 260 750 420 Q930 700 880 1920 Z" fill={KAFAN} stroke={INK} strokeWidth="12" />
          <path d="M470 320 Q540 220 610 320" stroke={TALI} strokeWidth="26" fill="none" />
          <path d="M540 270 L508 185 M540 270 L574 185" stroke={KAFAN} strokeWidth="36" strokeLinecap="round" />
          <g transform={`translate(540 0) scale(${1 - turn * 0.45} 1) translate(-540 0) translate(${turn * 60} 0)`}>
            <ellipse cx="540" cy="820" rx="230" ry="300" fill="#141820" />
            <ellipse cx="540" cy="830" rx="196" ry="266" fill={WAJAH} stroke={INK} strokeWidth="8" />
            <path d="M360 950 Q540 1120 720 950 Q680 1080 540 1095 Q400 1080 360 950 Z" fill={WAJAH_D} />
            <ellipse cx="465" cy="790" rx="64" ry="76" fill="#020202" /><ellipse cx="615" cy="790" rx="64" ry="76" fill="#020202" />
            <path d="M540 850 L526 930 L554 930" stroke={WAJAH_D} strokeWidth="7" fill="none" />
            <path d="M480 1000 Q540 985 600 1000" stroke="#151515" strokeWidth="10" fill="none" />
          </g>
          <path d="M260 1230 Q540 1300 820 1230" stroke={TALI} strokeWidth="28" fill="none" />
        </g>
      </svg>
    );
  }
  const sway = Math.sin(f / 11) * 3; const look = 10 * ease((T - 0.4) / 0.5);
  return (
    <svg width={400} height={1260} viewBox="0 0 400 1260">
      <ellipse cx="200" cy="1250" rx="110" ry="12" fill="#000" opacity="0.5" />
      <g transform={`rotate(${sway} 200 1250)`}>
        <path d="M200 80 Q60 100 70 330 Q50 760 90 1110 Q110 1230 200 1240 Q290 1230 310 1110 Q350 760 330 330 Q340 100 200 80 Z" fill={KAFAN} stroke={INK} strokeWidth="8" />
        <path d="M100 350 Q200 375 300 350 M105 1100 Q200 1125 295 1100" stroke={TALI} strokeWidth="14" fill="none" />
        <path d="M200 120 Q180 600 200 1200" stroke={KAFAN_D} strokeWidth="8" fill="none" />
        {[0, 1, 2].map((i) => <path key={i} d={`M${120 + i * 70} 400 Q${110 + i * 75} 800 ${130 + i * 70} 1100`} stroke={KAFAN_D} strokeWidth="4" fill="none" opacity="0.5" />)}
        <g transform={`rotate(${look} 200 330)`}>
          <path d="M200 60 L176 12 M200 60 L226 12" stroke={KAFAN} strokeWidth="22" strokeLinecap="round" />
          <path d="M150 92 Q200 60 250 92" stroke={TALI} strokeWidth="14" fill="none" />
          <ellipse cx="200" cy="210" rx="72" ry="92" fill={KAFAN} stroke={INK} strokeWidth="6" />
          <path d="M150 170 Q200 150 250 170" stroke={KAFAN_D} strokeWidth="5" fill="none" />
          {look > 2 && <ellipse cx={262 - (10 - look) * 2} cy="214" rx={look * 1.2} ry="40" fill="#141820" />}
        </g>
        <circle cx="200" cy="350" r="16" fill={TALI} />
        {[0, 1].map((i) => <ellipse key={i} cx={150 + i * 100} cy={950 + i * 120} rx="34" ry="18" fill="#7a3a2c" opacity="0.35" />)}
      </g>
    </svg>
  );
};
export default Pocong;
