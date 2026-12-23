import React from 'react';
import type {AssetProps} from '../../engine/types';

// Genderuwo Saranjana (desain baru): rahang besar seperti kera, gigi bawah tajam berderet, surai rambut panjang kusut menutup bahu,
// bulu cokelat kemerahan gelap, mata merah kecil menyala dalam rongga gelap menatap LURUS ke depan (ke kaca mobil), napas berat beruap.
// berdiri (900x1100, setengah badan, semak di depannya dari prop semak_depan). tangan (1080x1920: tangan berbulu dari kanan melingkari batang kelapa,
// jari & cakar mencengkeram makin kuat, batang bergetar).
const INK = '#030303', BULU = '#4e362c', BULU_L = '#9a745c', KULIT = '#6a5244', KULIT_L = '#94786a', MERAH = '#ff2a12';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };

const Genderuwo: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const br = Math.sin(f / 13);
  if (pose === 'tangan') {
    const g = ease(T * 1.4); const tr = Math.sin(f * 1.6) * 3 * g;
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <g transform={`translate(${tr} 0)`}>
          <path d="M1140 700 Q960 760 800 860 L760 1100 Q960 1160 1140 1240 Z" fill={BULU} stroke={INK} strokeWidth="10" />
          {Array.from({length: 16}, (_, i) => <path key={i} d={`M${820 + (i % 6) * 54} ${780 + Math.floor(i / 6) * 150} q${20 + Math.sin(f / 9 + i) * 8} 60 50 100`} stroke={BULU_L} strokeWidth="9" fill="none" opacity="0.7" />)}
          <path d="M800 860 Q720 900 700 980 Q700 1060 760 1100 Z" fill={KULIT} stroke={INK} strokeWidth="9" />
          {[0, 1, 2, 3].map((i) => { const by = 900 + i * 60; const tx = 420 - g * 30, ty = by - 30 + i * 20; return <g key={i}>
            <path d={`M720 ${by} Q560 ${by - 40} ${tx} ${ty}`} stroke={INK} strokeWidth="64" strokeLinecap="round" fill="none" />
            <path d={`M720 ${by} Q560 ${by - 40} ${tx} ${ty}`} stroke={KULIT} strokeWidth="52" strokeLinecap="round" fill="none" />
            <path d={`M560 ${by - 46} q12 10 24 0`} stroke={KULIT_L} strokeWidth="6" fill="none" />
            <path d={`M${tx} ${ty} Q${tx - 70} ${ty + 20} ${tx - 90 - g * 20} ${ty + 70}`} stroke="#ddd2c0" strokeWidth="22" strokeLinecap="round" fill="none" />
            <path d={`M${tx} ${ty} Q${tx - 70} ${ty + 20} ${tx - 90 - g * 20} ${ty + 70}`} stroke="#141010" strokeWidth="14" strokeLinecap="round" fill="none" />
          </g>; })}
          <path d="M720 1120 Q600 1140 520 1110 Q500 1080 540 1060 Q640 1070 720 1060 Z" fill={KULIT} stroke={INK} strokeWidth="8" />
        </g>
        {Array.from({length: 8}, (_, i) => { const p = ((f / 12) + i / 8) % 1; return <rect key={i} x={340 + (i * 47) % 380} y={1180 + p * 300} width="8" height="18" fill="#6a5a44" opacity={g * (1 - p)} transform={`rotate(${f * 6 + i * 40} ${344 + (i * 47) % 380} ${1190 + p * 300})`} />; })}
      </svg>
    );
  }
  const blink = f % 150 > 145;
  return (
    <svg width={900} height={1100} viewBox="0 0 900 1100">
      <g transform={`translate(0 ${br * 8})`}>
        <path d="M30 1100 Q40 620 200 480 Q320 400 450 400 Q580 400 700 480 Q860 620 870 1100 Z" fill={BULU} stroke={INK} strokeWidth="10" />
        {Array.from({length: 26}, (_, i) => <path key={i} d={`M${70 + (i % 9) * 92} ${500 + Math.floor(i / 9) * 200} q${Math.sin(f / 11 + i) * 12} 90 -10 170`} stroke={BULU_L} strokeWidth="11" fill="none" opacity="0.6" />)}
        <g transform={`rotate(${Math.sin(f / 50) * 2} 450 450)`}>
          {Array.from({length: 18}, (_, i) => <path key={'s' + i} d={`M${260 + i * 22} 160 q${-40 + i * 4 + Math.sin(f / 10 + i) * 10} 220 ${-70 + i * 8 + Math.sin(f / 12 + i) * 14} ${420 + (i % 5) * 40}`} stroke="#22140e" strokeWidth="20" strokeLinecap="round" fill="none" />)}
          <ellipse cx="450" cy="320" rx="180" ry="190" fill={BULU} stroke={INK} strokeWidth="9" />
          <path d="M320 280 Q450 230 580 280 Q620 420 560 500 Q450 560 340 500 Q280 420 320 280 Z" fill={KULIT} stroke={INK} strokeWidth="8" />
          <path d="M310 290 Q450 240 590 290 L580 330 Q450 290 320 330 Z" fill="#1a100c" />
          {!blink ? [-1, 1].map((sd) => <g key={sd}><ellipse cx={450 + sd * 70} cy="330" rx="30" ry="18" fill="#140404" /><circle cx={450 + sd * 70} cy="332" r="11" fill={MERAH} /><circle cx={450 + sd * 70} cy="332" r="36" fill={MERAH} opacity={0.3 + 0.12 * Math.sin(f / 4)} /></g>) : [-1, 1].map((sd) => <path key={sd} d={`M${422 + sd * 70} 332 h56`} stroke="#140404" strokeWidth="6" />)}
          <path d="M410 380 Q450 410 490 380" stroke="#2a1a12" strokeWidth="12" fill="none" />
          <path d={`M350 450 Q450 ${470 + Math.abs(br) * 16} 550 450 Q540 520 450 530 Q360 520 350 450 Z`} fill="#140606" stroke={INK} strokeWidth="6" />
          {Array.from({length: 7}, (_, i) => <path key={'t' + i} d={`M${372 + i * 26} ${470 + Math.abs(br) * 10} l12 -26 l12 26 Z`} fill="#e6dcc4" stroke={INK} strokeWidth="3" />)}
        </g>
        {[0, 1, 2].map((i) => { const p = ((f / 46) + i / 3) % 1; return <ellipse key={'u' + i} cx={450 + Math.sin(i) * 20} cy={520 + p * 80} rx={24 + p * 70} ry={14 + p * 30} fill="#dfe6ea" opacity={0.3 * (1 - p) * (br < 0 ? 1 : 0.4)} />; })}
      </g>
    </svg>
  );
};
export default Genderuwo;
