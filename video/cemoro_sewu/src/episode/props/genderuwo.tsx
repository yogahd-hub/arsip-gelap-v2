import React from 'react';
import type {AssetProps} from '../../engine/types';

// Genderuwo (BERGERAK): makhluk sangat tinggi besar, kulit gelap berbulu lebat, bahu bungkuk, mata merah menyala, gigi taring, cakar panjang.
// berdiri (900x1700, anchor bawah): napas berat (dada & bahu naik-turun, uap napas), kepala pelan miring memperhatikan, mata berkedip lalu menyala, condong maju.
// tangan (1080x1920): tangan raksasa berbulu mencengkeram batang cemara (batang x300-780), jari mengetat, cakar menancap.
const INK = '#030303', BULU = '#2e231a', BULU_L = '#6a543e', KULIT = '#4a3a2c', MERAH = '#ff2a1a', CAKAR = '#d8d0b8';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };

const Bulu: React.FC<{cx: number; cy: number; rx: number; ry: number; n: number; f: number}> = ({cx, cy, rx, ry, n, f}) => <g>
  {Array.from({length: n}, (_, i) => { const a = (i / n) * Math.PI * 2; const x = cx + Math.cos(a) * rx, y = cy + Math.sin(a) * ry; return <path key={i} d={`M${x} ${y} q${Math.cos(a) * 30 + Math.sin(f / 10 + i) * 5} ${Math.sin(a) * 30 + 10} ${Math.cos(a) * 50} ${Math.sin(a) * 40 + 30}`} stroke={BULU} strokeWidth="12" strokeLinecap="round" fill="none" />; })}
</g>;

const Genderuwo: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D);
  if (pose === 'tangan') {
    const grip = ease(T / 0.5);
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <path d="M1100 1920 Q900 1500 820 1200 L940 1080 Q1060 1300 1120 1500 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
        {Array.from({length: 30}, (_, i) => <path key={i} d={`M${860 + (i * 37) % 240} ${1150 + (i * 53) % 700} l-30 ${20 + Math.sin(f / 8 + i) * 6}`} stroke={BULU_L} strokeWidth="8" strokeLinecap="round" />)}
        <path d="M940 1080 Q900 820 820 760 L780 780 Q760 1000 820 1200 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
        {[0, 1, 2, 3].map((i) => { const y = 700 + i * 140; const bend = 40 + grip * 60; return <g key={i}>
          <path d={`M860 ${y + 40} Q700 ${y} ${620 - grip * 30} ${y + 20} Q${560 - grip * 20} ${y + 40 + bend * 0.2} ${540 - grip * 10} ${y + bend}`} stroke={KULIT} strokeWidth="58" strokeLinecap="round" fill="none" />
          <path d={`M860 ${y + 40} Q700 ${y} ${620 - grip * 30} ${y + 20}`} stroke={BULU_L} strokeWidth="10" strokeDasharray="10 16" fill="none" />
          <path d={`M${540 - grip * 10} ${y + bend} q-10 ${40 + grip * 20} ${10 + grip * 6} ${80 + grip * 20}`} stroke={CAKAR} strokeWidth="22" strokeLinecap="round" fill="none" />
          <path d={`M${560} ${y + bend + 70} l-40 ${30 * grip}`} stroke="#140c08" strokeWidth="6" opacity={grip} />
        </g>; })}
        <path d="M860 1300 Q760 1250 700 1300 Q650 1360 700 1400" stroke={KULIT} strokeWidth="60" strokeLinecap="round" fill="none" />
        <path d="M700 1400 q-20 30 0 70" stroke={CAKAR} strokeWidth="22" strokeLinecap="round" fill="none" />
      </svg>
    );
  }
  const br = Math.sin(f / 16); const lean = ease(T) * 6; const tilt = -8 * ease((T - 0.2) / 0.5) + Math.sin(f / 25) * 2;
  const blink = (f % 90) < 4; const glow = 0.7 + 0.3 * Math.sin(f / 6);
  const puff = (f % 64) / 64;
  return (
    <svg width={900} height={1700} viewBox="0 0 900 1700">
      <g transform={`rotate(${lean} 450 1700)`}>
        {/* badan besar bungkuk */}
        <path d={`M120 1700 Q60 1100 180 ${760 - br * 10} Q300 ${600 - br * 14} 450 ${590 - br * 14} Q600 ${600 - br * 14} 720 ${760 - br * 10} Q840 1100 780 1700 Z`} fill={KULIT} stroke={INK} strokeWidth="10" />
        <Bulu cx={450} cy={1000} rx={330} ry={400} n={46} f={f} />
        {Array.from({length: 60}, (_, i) => <path key={i} d={`M${170 + (i * 97) % 560} ${700 + (i * 131) % 900} l${-14 + Math.sin(f / 9 + i) * 4} 34`} stroke={BULU_L} strokeWidth="8" strokeLinecap="round" />)}
        {/* lengan menjuntai panjang */}
        {[-1, 1].map((sd) => <g key={sd}>
          <path d={`M${450 + sd * 250} ${800 - br * 10} Q${450 + sd * 360} 1100 ${450 + sd * 320} 1480`} stroke={KULIT} strokeWidth="110" strokeLinecap="round" fill="none" />
          {[0, 1, 2].map((j) => <path key={j} d={`M${450 + sd * (300 + j * 20)} 1500 l${sd * 10} 80`} stroke={CAKAR} strokeWidth="14" strokeLinecap="round" />)}
        </g>)}
        {/* kepala menjorok ke depan */}
        <g transform={`translate(0 ${-br * 12}) rotate(${tilt} 450 640)`}>
          <ellipse cx="450" cy="520" rx="190" ry="170" fill={KULIT} stroke={INK} strokeWidth="10" />
          <Bulu cx={450} cy={470} rx={190} ry={150} n={30} f={f} />
          <path d="M300 470 Q450 420 600 470" stroke="#0e0a08" strokeWidth="34" fill="none" />
          {!blink && <g opacity={glow}>
            <ellipse cx="385" cy="520" rx="54" ry="30" fill={MERAH} opacity="0.35" /><ellipse cx="515" cy="520" rx="54" ry="30" fill={MERAH} opacity="0.35" />
            <ellipse cx="385" cy="520" rx="22" ry="14" fill="#ff5a30" /><ellipse cx="515" cy="520" rx="22" ry="14" fill="#ff5a30" />
          </g>}
          <path d="M390 610 Q450 640 510 610 Q490 650 450 655 Q410 650 390 610 Z" fill="#0a0404" stroke={INK} strokeWidth="5" />
          <path d="M405 615 l8 30 l8 -26 M480 618 l8 28 l8 -30" fill={CAKAR} />
        </g>
        {/* uap napas */}
        <ellipse cx={450 + puff * 60} cy={680 + puff * 30} rx={30 + puff * 120} ry={18 + puff * 60} fill="#e8e8d8" opacity={0.25 * (1 - puff)} />
      </g>
    </svg>
  );
};
export default Genderuwo;
