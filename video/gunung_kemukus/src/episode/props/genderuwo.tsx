import React from 'react';
import type {AssetProps} from '../../engine/types';

// Genderuwo Gunung Kemukus (BERGERAK): sangat tinggi besar, membungkuk, kulit gelap berbulu lebat (cukup terang agar terbaca), mata merah menyala, taring.
// berdiri (900x1700): napas berat (dada & bahu naik-turun, uap), kepala pelan miring memperhatikan palu, mata berkedip lalu menyala, condong maju.
// tangan (1080x1920): tangan raksasa mencengkeram tiang bambu (x≈470–540) — jari mengetat, bambu bergetar, serpih jatuh.
// wajah (1080x1920): close-up wajah berbulu mendekat dari gelap, mata makin menyala, mulut bertaring terbuka pelan, uap napas.
const INK = '#030303', BULU = '#2c2426', BULU_L = '#706260', KULIT = '#4e4442', MERAH = '#ff2a1a', CAKAR = '#e0d8c0';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const Bulu: React.FC<{cx: number; cy: number; rx: number; ry: number; n: number; f: number; w?: number}> = ({cx, cy, rx, ry, n, f, w = 12}) => <g>
  {Array.from({length: n}, (_, i) => { const a = (i / n) * Math.PI * 2; const x = cx + Math.cos(a) * rx, y = cy + Math.sin(a) * ry; return <path key={i} d={`M${x} ${y} q${Math.cos(a) * 30 + Math.sin(f / 10 + i) * 5} ${Math.sin(a) * 30 + 10} ${Math.cos(a) * 50} ${Math.sin(a) * 40 + 30}`} stroke={BULU} strokeWidth={w} strokeLinecap="round" fill="none" />; })}
</g>;

const Genderuwo: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D);
  if (pose === 'tangan') {
    const grip = ease(T / 0.5);
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <path d="M1100 1920 Q900 1500 820 1180 L960 1060 Q1080 1300 1140 1500 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
        {Array.from({length: 30}, (_, i) => <path key={i} d={`M${860 + (i * 37) % 240} ${1150 + (i * 53) % 700} l-30 ${20 + Math.sin(f / 8 + i) * 6}`} stroke={BULU_L} strokeWidth="8" strokeLinecap="round" />)}
        <path d="M960 1060 Q920 820 840 760 L800 780 Q760 1000 820 1180 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
        {[0, 1, 2, 3].map((i) => { const y = 700 + i * 140; return <g key={i}>
          <path d={`M860 ${y + 40} Q700 ${y} ${600 - grip * 40} ${y + 20} Q${520 - grip * 30} ${y + 40} ${470 - grip * 20} ${y + 60 + grip * 20}`} stroke={KULIT} strokeWidth="58" strokeLinecap="round" fill="none" />
          <path d={`M860 ${y + 40} Q700 ${y} ${600 - grip * 40} ${y + 20}`} stroke={BULU_L} strokeWidth="10" strokeDasharray="10 16" fill="none" />
          <path d={`M${470 - grip * 20} ${y + 60 + grip * 20} q-10 ${30 + grip * 20} ${14} ${70 + grip * 20}`} stroke={CAKAR} strokeWidth="22" strokeLinecap="round" fill="none" />
        </g>; })}
        {Array.from({length: 6}, (_, i) => { const p = ((f / 25) + i / 6) % 1; return <rect key={'s' + i} x={490 + i * 8} y={1300 + p * 600} width="10" height="18" fill="#a8925a" opacity={(1 - p) * grip} transform={`rotate(${f * 6 + i * 50} ${495 + i * 8} ${1300 + p * 600})`} />; })}
      </svg>
    );
  }
  if (pose === 'wajah') {
    const s = 0.95 + ease(T) * 0.2; const glow = 0.6 + ease(T * 1.3) * 0.4 + 0.1 * Math.sin(f / 4); const open = ease((T - 0.3) / 0.5); const puff = (f % 60) / 60;
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <g transform={`translate(540 950) scale(${s}) rotate(${Math.sin(f / 25) * 2}) translate(-540 -950)`}>
          <ellipse cx="540" cy="900" rx="430" ry="520" fill={KULIT} stroke={INK} strokeWidth="12" />
          <Bulu cx={540} cy={860} rx={420} ry={500} n={60} f={f} w={18} />
          {Array.from({length: 70}, (_, i) => <path key={i} d={`M${200 + (i * 97) % 680} ${420 + (i * 131) % 900} l${-14 + Math.sin(f / 9 + i) * 4} 40`} stroke={BULU_L} strokeWidth="9" strokeLinecap="round" />)}
          <path d="M240 700 Q540 600 840 700" stroke="#1e1610" strokeWidth="60" fill="none" />
          <ellipse cx="420" cy="790" rx="96" ry="54" fill="#140c08" /><ellipse cx="660" cy="790" rx="96" ry="54" fill="#140c08" />
          <g opacity={glow}>
            <ellipse cx="420" cy="790" rx="90" ry="50" fill={MERAH} opacity="0.35" /><ellipse cx="660" cy="790" rx="90" ry="50" fill={MERAH} opacity="0.35" />
            <ellipse cx="420" cy="790" rx="36" ry="22" fill="#ff5a30" /><ellipse cx="660" cy="790" rx="36" ry="22" fill="#ff5a30" />
            <ellipse cx="420" cy="790" rx="12" ry="18" fill="#200" /><ellipse cx="660" cy="790" rx="12" ry="18" fill="#200" />
          </g>
          <path d="M490 880 Q540 940 590 880 L600 960 Q540 990 480 960 Z" fill="#2a1e16" stroke={INK} strokeWidth="6" />
          <path d={`M380 1060 Q540 ${1030 - open * 10} 700 1060 Q680 ${1110 + open * 90} 540 ${1120 + open * 100} Q400 ${1110 + open * 90} 380 1060 Z`} fill="#0a0404" stroke={INK} strokeWidth="8" />
          <path d={`M430 1066 l14 ${50 + open * 30} l14 ${-48 - open * 30} M622 1066 l14 ${48 + open * 30} l14 ${-50 - open * 30}`} fill={CAKAR} stroke={INK} strokeWidth="4" />
        </g>
        <ellipse cx={540 + puff * 80} cy={1300 + puff * 40} rx={40 + puff * 220} ry={30 + puff * 100} fill="#e8e8d8" opacity={0.25 * (1 - puff)} />
      </svg>
    );
  }
  const br = Math.sin(f / 16); const lean = ease(T) * 6; const tilt = -10 * ease((T - 0.2) / 0.5) + Math.sin(f / 25) * 2;
  const blink = (f % 90) < 4; const glow = 0.7 + 0.3 * Math.sin(f / 6); const puff = (f % 64) / 64;
  return (
    <svg width={900} height={1700} viewBox="0 0 900 1700">
      <g transform={`rotate(${lean} 450 1700)`}>
        <path d={`M120 1700 Q60 1100 180 ${760 - br * 10} Q300 ${600 - br * 14} 450 ${590 - br * 14} Q600 ${600 - br * 14} 720 ${760 - br * 10} Q840 1100 780 1700 Z`} fill={KULIT} stroke={INK} strokeWidth="10" />
        <Bulu cx={450} cy={1000} rx={330} ry={400} n={46} f={f} />
        {Array.from({length: 60}, (_, i) => <path key={i} d={`M${170 + (i * 97) % 560} ${700 + (i * 131) % 900} l${-14 + Math.sin(f / 9 + i) * 4} 34`} stroke={BULU_L} strokeWidth="8" strokeLinecap="round" />)}
        {[-1, 1].map((sd) => <g key={sd}><path d={`M${450 + sd * 250} ${800 - br * 10} Q${450 + sd * 360} 1100 ${450 + sd * 320} 1480`} stroke={KULIT} strokeWidth="110" strokeLinecap="round" fill="none" />{[0, 1, 2].map((j) => <path key={j} d={`M${450 + sd * (300 + j * 20)} 1500 l${sd * 10} 80`} stroke={CAKAR} strokeWidth="14" strokeLinecap="round" />)}</g>)}
        <g transform={`translate(0 ${-br * 12}) rotate(${tilt} 450 640)`}>
          <ellipse cx="450" cy="520" rx="190" ry="170" fill={KULIT} stroke={INK} strokeWidth="10" />
          <Bulu cx={450} cy={470} rx={190} ry={150} n={30} f={f} />
          <path d="M300 470 Q450 420 600 470" stroke="#1e1610" strokeWidth="34" fill="none" />
          {Array.from({length: 14}, (_, i) => <path key={'g' + i} d={`M${290 + i * 24} 400 q${Math.sin(f / 12 + i) * 14} 200 ${-20 + Math.sin(f / 10 + i) * 20} ${320 + (i % 4) * 60}`} stroke="#1a1416" strokeWidth={16} strokeLinecap="round" fill="none" />)}
          <path d="M380 640 l-6 60 l20 -50 M520 640 l6 60 l-20 -50" fill="#e0d8c0" stroke="#030303" strokeWidth="3" />
          {!blink && <g opacity={glow}><ellipse cx="385" cy="520" rx="54" ry="30" fill={MERAH} opacity="0.35" /><ellipse cx="515" cy="520" rx="54" ry="30" fill={MERAH} opacity="0.35" /><ellipse cx="385" cy="520" rx="22" ry="14" fill="#ff5a30" /><ellipse cx="515" cy="520" rx="22" ry="14" fill="#ff5a30" /></g>}
          <path d="M390 610 Q450 640 510 610 Q490 650 450 655 Q410 650 390 610 Z" fill="#0a0404" stroke={INK} strokeWidth="5" />
          <path d="M405 615 l8 30 l8 -26 M480 618 l8 28 l8 -30" fill={CAKAR} />
        </g>
        <ellipse cx={450 + puff * 60} cy={680 + puff * 30} rx={30 + puff * 120} ry={18 + puff * 60} fill="#e8e8d8" opacity={0.25 * (1 - puff)} />
      </g>
    </svg>
  );
};
export default Genderuwo;
