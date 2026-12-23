import React from 'react';
import type {AssetProps} from '../../engine/types';

// Genderuwo Wilhelmina (desain baru): penghuni terowongan — bulu kasar abu-kehitaman basah berlumut hijau di bahu, wajah panjang dengan moncong menonjol,
// alis tebal menyatu, hidung lebar, mulut terbuka bernapas berat beruap, mata merah menyala yang bergeser mengikuti langkah, kepala sedikit tertunduk (membungkuk).
// berdiri (900x1100, setengah badan, bingkai ceruk dari prop ceruk_depan) · tangan (1080x1920: tangan berbulu dari atas, jari mengait tepi bata, cakar menggores).
const INK = '#030303', BULU = '#3a3c3a', BULU_L = '#7a7e78', LUMUT = '#4a6a2a', KULIT = '#5a524a', KULIT_L = '#867a6e', MERAH = '#ff2a12';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };

const Genderuwo: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const br = Math.sin(f / 12);
  if (pose === 'tangan') {
    const g = ease(T * 1.4); const tr = Math.sin(f * 1.5) * 2 * g;
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <g transform={`translate(${tr} ${g * 40})`}>
          <path d="M380 -40 Q360 400 400 780 L700 800 Q760 400 760 -40 Z" fill={BULU} stroke={INK} strokeWidth="10" />
          {Array.from({length: 18}, (_, i) => <path key={i} d={`M${410 + (i % 5) * 64} ${Math.floor(i / 5) * 200} q${Math.sin(f / 9 + i) * 10} 100 -16 190`} stroke={BULU_L} strokeWidth="9" fill="none" opacity="0.6" />)}
          <ellipse cx="560" cy="200" rx="120" ry="60" fill={LUMUT} opacity="0.5" />
          <path d="M400 760 Q340 860 360 960 L740 960 Q760 860 700 780 Z" fill={KULIT} stroke={INK} strokeWidth="9" />
          {[0, 1, 2, 3].map((i) => { const bx = 400 + i * 100, by = 940, tx = 380 + i * 110, ty = 1060 + g * 20; return <g key={i}>
            <path d={`M${bx} ${by} Q${bx - 10} ${by + 60} ${tx} ${ty}`} stroke={INK} strokeWidth="66" strokeLinecap="round" fill="none" />
            <path d={`M${bx} ${by} Q${bx - 10} ${by + 60} ${tx} ${ty}`} stroke={KULIT} strokeWidth="54" strokeLinecap="round" fill="none" />
            <path d={`M${bx - 10} ${by + 30} q14 8 26 0`} stroke={KULIT_L} strokeWidth="6" fill="none" />
            <path d={`M${tx} ${ty + 20} Q${tx + 4} ${ty + 90} ${tx - 14} ${ty + 150 + g * 30}`} stroke="#dad0c0" strokeWidth="22" strokeLinecap="round" fill="none" />
            <path d={`M${tx} ${ty + 20} Q${tx + 4} ${ty + 90} ${tx - 14} ${ty + 150 + g * 30}`} stroke="#121010" strokeWidth="14" strokeLinecap="round" fill="none" />
            <path d={`M${tx - 14} ${ty + 160} v${g * 120}`} stroke="#c8b8a0" strokeWidth="5" opacity={g * 0.7} />
          </g>; })}
        </g>
        {Array.from({length: 8}, (_, i) => { const p = ((f / 14) + i / 8) % 1; return <rect key={'d' + i} x={360 + (i * 61) % 460} y={1200 + p * 500} width="10" height="10" fill="#8a5a3a" opacity={g * (1 - p)} />; })}
      </svg>
    );
  }
  const eye = Math.sin(f / 26) * 12; const blink = f % 160 > 155;
  return (
    <svg width={900} height={1100} viewBox="0 0 900 1100">
      <g transform={`translate(0 ${br * 8})`}>
        <path d="M20 1100 Q30 640 190 500 Q320 420 450 420 Q580 420 710 500 Q870 640 880 1100 Z" fill={BULU} stroke={INK} strokeWidth="10" />
        {Array.from({length: 28}, (_, i) => <path key={i} d={`M${60 + (i % 10) * 82} ${520 + Math.floor(i / 10) * 200} l${-14 + Math.sin(f / 10 + i) * 6} 90 l20 60`} stroke={BULU_L} strokeWidth="9" fill="none" opacity="0.6" />)}
        {[200, 700].map((x) => <ellipse key={x} cx={x} cy="540" rx="110" ry="50" fill={LUMUT} opacity="0.6" />)}
        <g transform={`rotate(${8 + Math.sin(f / 45) * 2} 450 480)`}>
          <ellipse cx="450" cy="300" rx="170" ry="210" fill={BULU} stroke={INK} strokeWidth="9" />
          {Array.from({length: 12}, (_, i) => <path key={'r' + i} d={`M${310 + i * 26} 120 l${Math.sin(i) * 20} -40`} stroke={BULU} strokeWidth="18" strokeLinecap="round" />)}
          <path d="M340 250 Q450 210 560 250 Q590 400 560 500 Q450 570 340 500 Q310 400 340 250 Z" fill={KULIT} stroke={INK} strokeWidth="8" />
          <path d="M330 262 Q450 214 570 262" stroke="#141210" strokeWidth="30" strokeLinecap="round" fill="none" />
          {!blink ? [-1, 1].map((sd) => <g key={sd}><ellipse cx={450 + sd * 60} cy="300" rx="30" ry="20" fill="#1a0606" /><circle cx={450 + sd * 60 + eye} cy="300" r="12" fill={MERAH} /><circle cx={450 + sd * 60 + eye} cy="300" r="38" fill={MERAH} opacity={0.3 + 0.1 * Math.sin(f / 4)} /></g>) : [-1, 1].map((sd) => <path key={sd} d={`M${422 + sd * 60} 300 h56`} stroke="#141210" strokeWidth="6" />)}
          <path d="M400 340 Q450 420 500 340 Q520 400 450 420 Q380 400 400 340 Z" fill={KULIT_L} stroke={INK} strokeWidth="6" />
          <ellipse cx="430" cy="400" rx="10" ry="8" fill="#140a08" /><ellipse cx="470" cy="400" rx="10" ry="8" fill="#140a08" />
          <ellipse cx="450" cy={480 + Math.abs(br) * 6} rx="70" ry={22 + Math.abs(br) * 14} fill="#120606" stroke={INK} strokeWidth="5" />
          <path d="M392 470 l14 30 l12 -30 M488 470 l14 30 l12 -30" fill="#dcd2bc" />
        </g>
        {[0, 1, 2].map((i) => { const p = ((f / 44) + i / 3) % 1; return <ellipse key={'u' + i} cx={460 + Math.sin(i) * 20} cy={540 + p * 90} rx={24 + p * 70} ry={14 + p * 30} fill="#dfe6ea" opacity={0.3 * (1 - p) * (br < 0 ? 1 : 0.4)} />; })}
      </g>
    </svg>
  );
};
export default Genderuwo;
