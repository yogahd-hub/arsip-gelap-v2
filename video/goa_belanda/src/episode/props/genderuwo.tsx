import React from 'react';
import type {AssetProps} from '../../engine/types';

// Genderuwo Goa Belanda (desain baru): raksasa berperut besar, bulu keriting rapat cokelat-arang, kepala kecil dibanding bahu raksasa yang membungkuk,
// hidung pesek lebar, telinga runcing kecil, mata merah menyala yang menyipit lalu membelalak & bergeser mengikuti langkah, napas berat beruap, bahu naik-turun.
// berdiri (900x1100, setengah badan di balik tiang beton dari prop tiang_depan) · tangan (1080x1920: telapak lebar menempel di dinding batu,
// jari renggang berbuku menekan, cakar menancap & menggores turun, serpihan batu berjatuhan).
const INK = '#030303', BULU = '#3a2e28', BULU_L = '#7e6a5c', KULIT = '#5e4a40', KULIT_L = '#8a7064', MERAH = '#ff2a12';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };

const Genderuwo: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const br = Math.sin(f / 13);
  if (pose === 'tangan') {
    const g = ease(T * 1.3); const slide = ease((T - 0.4) / 0.5) * 120;
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        {[0, 1, 2, 3].map((i) => <path key={'g' + i} d={`M${270 + i * 150} ${760 + (i === 0 ? 120 : 0)} v${slide}`} stroke="#c8c0b0" strokeWidth="8" opacity={0.6 * g} />)}
        <g transform={`translate(${Math.sin(f * 1.4) * 2 * g} ${slide})`}>
          <path d="M1120 1960 Q900 1500 760 1240 L980 1100 Q1120 1300 1120 1500 Z" fill={BULU} stroke={INK} strokeWidth="10" />
          {Array.from({length: 22}, (_, i) => <circle key={i} cx={820 + (i % 5) * 60} cy={1200 + Math.floor(i / 5) * 140} r="18" fill="none" stroke={BULU_L} strokeWidth="6" opacity="0.6" />)}
          <path d="M760 1240 Q560 1260 440 1180 Q400 1040 480 980 Q640 960 860 1060 L980 1100 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
          {[0, 1, 2, 3].map((i) => { const bx = 470 + i * 110, by = 1000 + Math.abs(i - 1.5) * 20, tx = 270 + i * 150 + (i === 0 ? -20 : 0), ty = 760 + (i === 0 ? 120 : 0) - g * 10; return <g key={i}>
            <path d={`M${bx} ${by} Q${(bx + tx) / 2} ${(by + ty) / 2 + 20} ${tx} ${ty}`} stroke={INK} strokeWidth="70" strokeLinecap="round" fill="none" />
            <path d={`M${bx} ${by} Q${(bx + tx) / 2} ${(by + ty) / 2 + 20} ${tx} ${ty}`} stroke={KULIT} strokeWidth="58" strokeLinecap="round" fill="none" />
            <path d={`M${(bx + tx) / 2 - 14} ${(by + ty) / 2} q14 -10 28 0`} stroke={KULIT_L} strokeWidth="7" fill="none" />
            <path d={`M${tx} ${ty} l${-10 + i * 4} -90`} stroke="#dcd0bc" strokeWidth="24" strokeLinecap="round" /><path d={`M${tx} ${ty} l${-10 + i * 4} -90`} stroke="#121010" strokeWidth="15" strokeLinecap="round" />
          </g>; })}
        </g>
        {Array.from({length: 10}, (_, i) => { const p = ((f / 12) + i / 10) % 1; return <rect key={'s' + i} x={260 + (i * 61) % 520} y={800 + slide + p * 700} width="10" height="10" fill="#7a7a72" opacity={g * (1 - p)} />; })}
      </svg>
    );
  }
  const open = ease((T - 0.3) / 0.15); const eye = Math.sin(f / 24) * 12; const blink = f % 170 > 165;
  return (
    <svg width={900} height={1100} viewBox="0 0 900 1100">
      <g transform={`translate(0 ${br * 9})`}>
        <path d="M10 1100 Q0 700 150 560 Q300 470 450 470 Q600 470 750 560 Q900 700 890 1100 Z" fill={BULU} stroke={INK} strokeWidth="10" />
        <ellipse cx="450" cy={900 + br * 12} rx="260" ry="200" fill={BULU_L} opacity="0.35" />
        {Array.from({length: 40}, (_, i) => <circle key={i} cx={60 + (i % 10) * 86} cy={600 + Math.floor(i / 10) * 130} r="20" fill="none" stroke={BULU_L} strokeWidth="6" opacity="0.5" />)}
        <g transform={`rotate(${6 + Math.sin(f / 40) * 2} 450 500)`}>
          <ellipse cx="450" cy="400" rx="140" ry="150" fill={BULU} stroke={INK} strokeWidth="9" />
          {[-1, 1].map((sd) => <path key={sd} d={`M${450 + sd * 120} 330 l${sd * 50} -60 l${-sd * 20} 80 Z`} fill={KULIT} stroke={INK} strokeWidth="5" />)}
          <path d="M350 360 Q450 320 550 360 Q570 460 530 520 Q450 560 370 520 Q330 460 350 360 Z" fill={KULIT} stroke={INK} strokeWidth="8" />
          <path d="M346 372 Q450 330 554 372" stroke="#120e0c" strokeWidth="24" strokeLinecap="round" fill="none" />
          {!blink ? [-1, 1].map((sd) => <g key={sd}><ellipse cx={450 + sd * 50} cy="404" rx="26" ry={8 + open * 12} fill="#1a0606" /><circle cx={450 + sd * 50 + eye * 0.6} cy="404" r={6 + open * 5} fill={MERAH} /><circle cx={450 + sd * 50 + eye * 0.6} cy="404" r={20 + open * 16} fill={MERAH} opacity={0.3 + 0.1 * Math.sin(f / 4)} /></g>) : [-1, 1].map((sd) => <path key={sd} d={`M${426 + sd * 50} 404 h48`} stroke="#120e0c" strokeWidth="6" />)}
          <ellipse cx="450" cy="458" rx="44" ry="26" fill={KULIT_L} stroke={INK} strokeWidth="5" /><circle cx="434" cy="462" r="8" fill="#120808" /><circle cx="466" cy="462" r="8" fill="#120808" />
          <path d={`M400 506 Q450 ${520 + Math.abs(br) * 10} 500 506`} stroke="#120606" strokeWidth="12" fill="none" />
        </g>
        {[0, 1, 2].map((i) => { const p = ((f / 42) + i / 3) % 1; return <ellipse key={'u' + i} cx={460 + Math.sin(i) * 20} cy={540 + p * 90} rx={20 + p * 60} ry={12 + p * 26} fill="#dfe6ea" opacity={0.3 * (1 - p) * (br < 0 ? 1 : 0.4)} />; })}
      </g>
    </svg>
  );
};
export default Genderuwo;
