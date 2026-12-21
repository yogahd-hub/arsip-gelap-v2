import React from 'react';
import type {AssetProps} from '../../engine/types';

// Pocong di balik kaca kecil pintu penghubung (1080x1920, kaca di x300-780 y470-1110). Tanpa latar sendiri.
// pose kaca: naik pelan dari bawah bingkai kaca, lalu mendekat dan bergoyang kaku. pose kaca_diam: posisi akhir (untuk sampul).
const INK = '#04060a', KAFAN = '#d2d4d0', KAFAN_D = '#9a9ea4', WAJAH = '#a4aaae', WAJAH_D = '#767c84', TALI = '#8a8472';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };

const Pocong: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = pose === 'kaca_diam' ? 1 : f / Math.max(1, D);
  const rise = (1 - ease(T / 0.35)) * 640;
  const s = 1 + ease((T - 0.35) / 0.6) * 0.14;
  const bob = pose === 'kaca_diam' ? 0 : Math.sin(f / 8) * 6;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <g transform={`translate(0 ${rise + bob}) translate(540 820) scale(${s}) translate(-540 -820)`}>
        <path d="M250 1600 Q200 700 360 420 Q540 280 720 420 Q880 700 830 1600 Z" fill={KAFAN} stroke={INK} strokeWidth="12" />
        <path d="M480 330 Q540 250 600 330" stroke={TALI} strokeWidth="24" fill="none" />
        <path d="M540 290 L515 220 M540 290 L570 220" stroke={KAFAN} strokeWidth="32" strokeLinecap="round" />
        <ellipse cx="540" cy="800" rx="210" ry="270" fill="#161a1e" />
        <ellipse cx="540" cy="810" rx="178" ry="240" fill={WAJAH} stroke={INK} strokeWidth="8" />
        <path d="M375 920 Q540 1080 705 920 Q670 1040 540 1055 Q410 1040 375 920 Z" fill={WAJAH_D} />
        <ellipse cx="470" cy="770" rx="58" ry="68" fill="#030303" /><ellipse cx="610" cy="770" rx="58" ry="68" fill="#030303" />
        <circle cx="470" cy="780" r="5" fill="#c8ccd0" opacity="0.6" /><circle cx="610" cy="780" r="5" fill="#c8ccd0" opacity="0.6" />
        <path d="M540 820 L527 895 L553 895" stroke={WAJAH_D} strokeWidth="7" fill="none" />
        <path d="M485 965 Q540 950 595 965" stroke="#151515" strokeWidth="10" fill="none" />
        <path d="M300 1130 Q540 1190 780 1130" stroke={TALI} strokeWidth="26" fill="none" />
        {[0, 1].map((i) => <path key={i} d={`M${330 + i * 400} 520 Q${350 + i * 380} 1000 ${320 + i * 420} 1600`} stroke={KAFAN_D} strokeWidth="6" fill="none" opacity="0.5" />)}
      </g>
    </svg>
  );
};
export default Pocong;
