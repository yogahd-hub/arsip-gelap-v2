import React from 'react';
import type {AssetProps} from '../../engine/types';

// Pocong Kaliwungu (desain baru): kain kafan putih kusam bernoda tanah & lembap kabut, lipatan kain melilit badan, tiga ikatan tali (atas kepala, leher, kaki)
// dengan ujung simpul menjuntai berkibar; wajah abu pucat dengan rongga mata hitam gelap tanpa bola mata, mulut terkatup garis tipis.
// berdiri (500x1500): MEMATUNG — badan bergoyang sangat pelan seperti ditiup angin, simpul berkibar, sesekali tersentak kecil mendekat (melompat pendek
//   mendarat memadat), kabut di kaki. wajah (1080x1920): wajah mendekat perlahan, rongga mata makin pekat, kepala sedikit miring, kain bergetar halus.
const INK = '#050505', KAFAN = '#d8d4c8', KAFAN_D = '#a8a294', NODA = '#7a6a54', WAJAH = '#9a9e98', WAJAH_D = '#6e726c', TALI = '#c8c0a8';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };

const Pocong: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D);
  if (pose === 'wajah') {
    const s = 0.95 + ease(T) * 0.22; const dark = 0.7 + ease(T) * 0.3; const tilt = ease((T - 0.5) / 0.4) * -6;
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <g transform={`translate(540 1000) scale(${s}) rotate(${tilt + Math.sin(f * 1.7) * 0.3}) translate(-540 -1000)`}>
          <path d="M180 1960 Q160 900 280 520 Q540 300 800 520 Q920 900 900 1960 Z" fill={KAFAN} stroke={INK} strokeWidth="10" />
          <path d="M280 520 Q540 300 800 520 L780 380 Q540 180 300 380 Z" fill={KAFAN_D} stroke={INK} strokeWidth="8" />
          <path d="M420 300 Q540 200 660 300 L640 230 Q540 140 440 230 Z" fill={TALI} stroke={INK} strokeWidth="6" />
          <path d={`M540 150 q${Math.sin(f / 6) * 30} -80 ${Math.sin(f / 5) * 50} -160`} stroke={TALI} strokeWidth="26" strokeLinecap="round" fill="none" />
          <path d="M340 620 Q540 500 740 620 Q790 900 700 1140 Q540 1240 380 1140 Q290 900 340 620 Z" fill={WAJAH} stroke={INK} strokeWidth="10" />
          {[-1, 1].map((sd) => <g key={sd}><ellipse cx={540 + sd * 110} cy="830" rx="78" ry="92" fill="#000" opacity={dark} /><ellipse cx={540 + sd * 110} cy="830" rx="96" ry="110" fill="none" stroke={WAJAH_D} strokeWidth="14" /></g>)}
          <path d="M520 900 L500 1000 L560 1000" stroke={WAJAH_D} strokeWidth="10" fill="none" />
          <path d="M470 1080 H610" stroke="#2a2a28" strokeWidth="10" />
          <path d="M300 1220 Q540 1320 780 1220 L780 1300 Q540 1400 300 1300 Z" fill={TALI} stroke={INK} strokeWidth="6" />
          {Array.from({length: 7}, (_, i) => <path key={i} d={`M${260 + i * 90} 1360 Q${280 + i * 90} 1600 ${250 + i * 94} 1960`} stroke={KAFAN_D} strokeWidth="8" fill="none" />)}
          {Array.from({length: 6}, (_, i) => <circle key={'n' + i} cx={300 + (i * 97) % 480} cy={1450 + (i * 61) % 400} r={14 + (i % 3) * 8} fill={NODA} opacity="0.35" />)}
        </g>
      </svg>
    );
  }
  const hopT = (f % 75) / 75; const hop = hopT > 0.85 ? Math.sin((hopT - 0.85) / 0.15 * Math.PI) * 40 : 0; const squash = hopT > 0.97 || hopT < 0.03 ? 0.96 : 1;
  const s = 1 + ease((T - 0.3) / 0.6) * 0.12; const sway = Math.sin(f / 18) * 2;
  return (
    <svg width={500} height={1500} viewBox="0 0 500 1500">
      <g transform={`translate(250 1500) scale(${s} ${s * squash}) translate(-250 -1500) translate(0 ${-hop}) rotate(${sway} 250 1480)`}>
        <ellipse cx="250" cy="1490" rx="120" ry="14" fill="#000" opacity="0.35" />
        <path d="M150 1460 Q120 1000 140 640 Q160 420 250 390 Q340 420 360 640 Q380 1000 350 1460 Q250 1490 150 1460 Z" fill={KAFAN} stroke={INK} strokeWidth="8" />
        {[0, 1, 2, 3].map((i) => <path key={i} d={`M${160 + i * 4} ${640 + i * 200} Q250 ${600 + i * 200} ${340 - i * 4} ${660 + i * 200}`} stroke={KAFAN_D} strokeWidth="8" fill="none" />)}
        {Array.from({length: 5}, (_, i) => <circle key={'n' + i} cx={180 + (i * 47) % 140} cy={1100 + (i * 71) % 300} r={10 + (i % 3) * 6} fill={NODA} opacity="0.35" />)}
        <path d="M200 280 Q250 230 300 280 L310 420 Q250 460 190 420 Z" fill={WAJAH} stroke={INK} strokeWidth="6" />
        {[-1, 1].map((sd) => <ellipse key={sd} cx={250 + sd * 26} cy="340" rx="16" ry="20" fill="#000" />)}
        <path d="M232 400 H268" stroke="#2a2a28" strokeWidth="5" />
        <path d="M180 290 Q250 160 320 290 L320 250 Q250 130 180 250 Z" fill={KAFAN} stroke={INK} strokeWidth="6" />
        <path d="M200 280 Q250 210 300 280" stroke={KAFAN_D} strokeWidth="8" fill="none" />
        {[[250, 190], [250, 470], [250, 1400]].map(([x, y], i) => <g key={'t' + i}><path d={`M${x - 70 + i * 0} ${y} Q${x} ${y + 16} ${x + 70} ${y}`} stroke={TALI} strokeWidth="18" fill="none" /><path d={`M${x} ${y + 6} q${Math.sin(f / 6 + i) * 20} ${i === 0 ? -60 : 50} ${Math.sin(f / 5 + i) * 34} ${i === 0 ? -110 : 90}`} stroke={TALI} strokeWidth="12" strokeLinecap="round" fill="none" /></g>)}
      </g>
    </svg>
  );
};
export default Pocong;
