import React from 'react';
import type {AssetProps} from '../../engine/types';

// Genderuwo Srandil (desain baru): raksasa membungkuk, bulu lebat cokelat-hitam kusut basah air laut, kepala besar dengan dahi menonjol,
// alis tebal, taring bawah mencuat, mata merah menyala yang MENGIKUTI (bola mata bergeser), bahu naik-turun napas berat + uap napas.
// berdiri (900x1100, setengah badan — batu karang di depannya dari prop batu_depan), tangan (1080x1920, cakar mencengkeram tepi karang, jari menekan).
const INK = '#030303', BULU = '#3a2e26', BULU_L = '#7a6656', KULIT = '#5e4c40', KULIT_L = '#8a7262', MERAH = '#ff2a12';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };

const Genderuwo: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const br = Math.sin(f / 14);
  if (pose === 'tangan') {
    const grip = ease(T * 1.5); const tr = Math.sin(f * 1.3) * 2 * grip;
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <g transform={`translate(${tr} ${grip * 30})`}>
          <path d="M700 -40 Q820 300 860 700 L1120 760 L1120 -40 Z" fill={BULU} stroke={INK} strokeWidth="10" />
          {Array.from({length: 22}, (_, i) => <path key={i} d={`M${760 + (i % 6) * 60} ${-20 + Math.floor(i / 6) * 180} q${-20 + Math.sin(f / 10 + i) * 8} 90 -10 180`} stroke={BULU_L} strokeWidth="9" fill="none" opacity="0.7" />)}
          <path d="M860 700 Q760 760 620 800 Q520 840 540 940 L900 960 Q1000 860 1000 740 Z" fill={KULIT} stroke={INK} strokeWidth="9" />
          {[0, 1, 2, 3].map((i) => { const bx = 600 + i * 90, by = 900; const tx = 380 + i * 150, ty = 1110 + (i === 0 ? 40 : 0) + grip * 30; const kx = (bx + tx) / 2 - 30, ky = by + 120 - grip * 30; return <g key={i}>
            <path d={`M${bx} ${by} Q${kx} ${ky} ${tx} ${ty}`} stroke={INK} strokeWidth="70" strokeLinecap="round" fill="none" />
            <path d={`M${bx} ${by} Q${kx} ${ky} ${tx} ${ty}`} stroke={KULIT} strokeWidth="58" strokeLinecap="round" fill="none" />
            <path d={`M${kx + 10} ${ky - 16} q14 10 26 0`} stroke={KULIT_L} strokeWidth="6" fill="none" />
            <path d={`M${tx - 20} ${ty + 10} Q${tx - 30} ${ty + 110} ${tx - 60} ${ty + 170}`} stroke="#d8cfc0" strokeWidth="22" strokeLinecap="round" fill="none" />
            <path d={`M${tx - 20} ${ty + 10} Q${tx - 30} ${ty + 110} ${tx - 60} ${ty + 170}`} stroke="#141010" strokeWidth="14" strokeLinecap="round" fill="none" />
          </g>; })}
        </g>
        {Array.from({length: 8}, (_, i) => { const p = ((f / 14) + i / 8) % 1; return <circle key={'b' + i} cx={360 + (i * 83) % 560} cy={1200 + p * 400} r="5" fill="#b0c4cc" opacity={grip * 0.6 * (1 - p)} />; })}
      </svg>
    );
  }
  const eye = Math.sin(f / 30) * 10; const blink = f % 110 > 104;
  return (
    <svg width={900} height={1100} viewBox="0 0 900 1100">
      <g transform={`translate(0 ${br * 8})`}>
        <path d={`M40 1100 Q30 640 180 470 Q300 380 450 380 Q600 380 720 470 Q870 640 860 1100 Z`} fill={BULU} stroke={INK} strokeWidth="10" />
        {Array.from({length: 30}, (_, i) => <path key={i} d={`M${80 + (i % 10) * 76} ${480 + Math.floor(i / 10) * 200} q${Math.sin(f / 12 + i) * 10} 80 -8 160`} stroke={BULU_L} strokeWidth="10" fill="none" opacity="0.7" />)}
        <ellipse cx="450" cy={700 + br * 10} rx="180" ry="120" fill={KULIT} opacity="0.5" />
        <g transform={`rotate(${Math.sin(f / 40) * 3} 450 420)`}>
          <ellipse cx="450" cy="300" rx="190" ry="200" fill={BULU} stroke={INK} strokeWidth="9" />
          {Array.from({length: 16}, (_, i) => <path key={'r' + i} d={`M${290 + i * 21} 130 q${Math.sin(f / 9 + i) * 12} 120 ${-10 + Math.sin(f / 11 + i) * 14} ${200 + (i % 4) * 50}`} stroke="#1e1612" strokeWidth="16" strokeLinecap="round" fill="none" />)}
          <path d="M330 250 Q450 200 570 250 Q600 380 540 460 Q450 500 360 460 Q300 380 330 250 Z" fill={KULIT} stroke={INK} strokeWidth="8" />
          <path d="M320 262 Q380 220 440 256 M460 256 Q520 220 580 262" stroke="#140e0a" strokeWidth="26" strokeLinecap="round" fill="none" />
          {!blink ? [-1, 1].map((sd) => <g key={sd}><ellipse cx={450 + sd * 62} cy="300" rx="34" ry="22" fill="#2a0806" /><circle cx={450 + sd * 62 + eye} cy="300" r="15" fill={MERAH} /><circle cx={450 + sd * 62 + eye} cy="300" r="40" fill={MERAH} opacity={0.3 + 0.1 * Math.sin(f / 4)} /></g>) : [-1, 1].map((sd) => <path key={sd} d={`M${420 + sd * 62} 300 h60`} stroke="#140e0a" strokeWidth="6" />)}
          <path d="M420 330 Q450 380 480 330" stroke="#3a2a22" strokeWidth="10" fill="none" />
          <path d={`M370 420 Q450 ${450 + br * 6} 530 420`} stroke="#140606" strokeWidth="14" fill="none" />
          <path d="M392 428 l-10 -54 l26 46 Z M508 428 l10 -54 l-26 46 Z" fill="#e8dcc0" stroke={INK} strokeWidth="4" />
        </g>
        {[0, 1, 2].map((i) => { const p = ((f / 50) + i / 3) % 1; return <ellipse key={'u' + i} cx={450 + p * 140} cy={440 - p * 120} rx={20 + p * 50} ry={14 + p * 30} fill="#dfe6ea" opacity={0.3 * (1 - p) * (br > 0 ? 1 : 0.4)} />; })}
      </g>
    </svg>
  );
};
export default Genderuwo;
