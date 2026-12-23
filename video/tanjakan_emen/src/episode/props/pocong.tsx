import React from 'react';
import type {AssetProps} from '../../engine/types';

// Pocong Tanjakan Emen (desain baru): kain kafan kusam kekuningan kotor tanah merah tebing, lipatan kain berlapis menutup dahi, wajah kelabu kehijauan
// dengan rongga mata hitam dalam & bibir pucat terbuka sedikit, tiga ikatan tali goni cokelat (kepala, leher, kaki) — ujung simpul atas panjang menjuntai.
// berdiri (500x1500): MEMATUNG di tepi tebing, terkena cahaya rem merah; melompat kecil sejajar (naik-turun cepat, mendarat memadat), simpul berkibar, kabut di kaki.
// wajah (1080x1920): wajah mendekat perlahan, rongga mata makin pekat, kain bergetar, kepala sedikit miring ke arah pintu.
const INK = '#050505', KAFAN = '#d8cfb8', KAFAN_D = '#a89c82', TANAH = '#8a4a2a', WAJAH = '#8a968a', WAJAH_D = '#5e6a5e', TALI = '#8a6a42';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };

const Pocong: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D);
  if (pose === 'wajah') {
    const s = 0.94 + ease(T) * 0.24; const tilt = ease((T - 0.4) / 0.4) * 7;
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <g transform={`translate(540 1000) scale(${s}) rotate(${tilt + Math.sin(f * 1.9) * 0.4}) translate(-540 -1000)`}>
          <path d="M160 1960 Q150 880 290 500 Q540 280 790 500 Q930 880 920 1960 Z" fill={KAFAN} stroke={INK} strokeWidth="10" />
          {Array.from({length: 8}, (_, i) => <circle key={i} cx={200 + (i * 97) % 680} cy={1300 + (i * 71) % 600} r={20 + (i % 3) * 12} fill={TANAH} opacity="0.35" />)}
          <path d="M330 640 Q540 520 750 640 Q790 900 710 1150 Q540 1250 370 1150 Q290 900 330 640 Z" fill={WAJAH} stroke={INK} strokeWidth="10" />
          <path d="M290 560 Q540 420 790 560 L780 700 Q540 600 300 700 Z" fill={KAFAN_D} stroke={INK} strokeWidth="8" />
          <path d="M310 600 Q540 500 770 600" stroke={KAFAN} strokeWidth="14" fill="none" />
          {[-1, 1].map((sd) => <g key={sd}><ellipse cx={540 + sd * 105} cy="840" rx="70" ry="84" fill="#000" opacity={0.75 + ease(T) * 0.25} /><ellipse cx={540 + sd * 105} cy="850" rx="88" ry="100" fill="none" stroke={WAJAH_D} strokeWidth="14" /></g>)}
          <path d="M520 920 L500 1010 L560 1010" stroke={WAJAH_D} strokeWidth="10" fill="none" />
          <ellipse cx="540" cy="1080" rx="56" ry={14 + ease(T) * 10} fill="#140a0a" stroke="#6e7a6e" strokeWidth="5" />
          <path d="M440 380 Q540 320 640 380" stroke={TALI} strokeWidth="30" fill="none" strokeLinecap="round" />
          <path d={`M540 360 q${Math.sin(f / 6) * 40} -120 ${Math.sin(f / 5) * 70} -260`} stroke={TALI} strokeWidth="24" strokeLinecap="round" fill="none" />
          <path d="M300 1240 Q540 1330 780 1240" stroke={TALI} strokeWidth="34" fill="none" />
        </g>
        <rect width="1080" height="1920" fill="#ff2418" opacity="0.08" />
      </svg>
    );
  }
  const cyc = (f % 40) / 40; const hop = Math.sin(cyc * Math.PI) * 50; const squash = cyc < 0.06 || cyc > 0.94 ? 0.95 : 1; const s = 1 + ease((T - 0.3) / 0.6) * 0.12;
  return (
    <svg width={500} height={1500} viewBox="0 0 500 1500">
      <ellipse cx="250" cy="1490" rx={120 - hop} ry="14" fill="#000" opacity="0.35" />
      <g transform={`translate(250 1500) scale(${s} ${s * squash}) translate(-250 -1500) translate(0 ${-hop})`}>
        <path d="M150 1460 Q118 1000 136 640 Q156 420 250 386 Q344 420 364 640 Q382 1000 350 1460 Q250 1490 150 1460 Z" fill={KAFAN} stroke={INK} strokeWidth="8" />
        {[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M${150 + i * 6} ${600 + i * 160} Q250 ${560 + i * 160} ${350 - i * 6} ${620 + i * 160}`} stroke={KAFAN_D} strokeWidth="8" fill="none" />)}
        {Array.from({length: 5}, (_, i) => <circle key={'n' + i} cx={170 + (i * 47) % 160} cy={1200 + (i * 53) % 220} r={12 + (i % 3) * 6} fill={TANAH} opacity="0.45" />)}
        <path d="M196 290 Q250 236 304 290 L312 420 Q250 460 188 420 Z" fill={WAJAH} stroke={INK} strokeWidth="6" />
        <path d="M186 300 Q250 250 314 300 L314 330 Q250 290 186 330 Z" fill={KAFAN_D} stroke={INK} strokeWidth="5" />
        {[-1, 1].map((sd) => <ellipse key={sd} cx={250 + sd * 26} cy="360" rx="16" ry="20" fill="#000" />)}
        <ellipse cx="250" cy="410" rx="14" ry="6" fill="#140a0a" />
        <path d="M176 300 Q250 150 324 300 L324 250 Q250 120 176 250 Z" fill={KAFAN} stroke={INK} strokeWidth="6" />
        {[[250, 180], [250, 470], [250, 1400]].map(([x, y], i) => <g key={'t' + i}><path d={`M${x - 74} ${y} Q${x} ${y + 18} ${x + 74} ${y}`} stroke={TALI} strokeWidth="18" fill="none" /><path d={`M${x} ${y + 6} q${Math.sin(f / 4 + i) * 24} ${i === 0 ? -80 : 50} ${Math.sin(f / 3 + i) * 40} ${i === 0 ? -150 : 90}`} stroke={TALI} strokeWidth="12" strokeLinecap="round" fill="none" /></g>)}
      </g>
    </svg>
  );
};
export default Pocong;
