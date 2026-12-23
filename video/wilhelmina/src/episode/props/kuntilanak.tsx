import React from 'react';
import type {AssetProps} from '../../engine/types';

// Kuntilanak Wilhelmina (desain baru): gaun putih panjang berkerah tinggi, kusam bernoda tanah di bawah, ujung gaun robek terseret di kerikil rel;
// rambut hitam ber-poni panjang menutup mata (satu mata merah menyala menembus helai), sebagian wajah bawah terlihat dengan senyum retak lebar.
// berdiri (640x1500): kepala menyentak miring, bahu terguncang tertawa lirih, poni & ujung rambut bergoyang, ujung gaun berkibar pelan, mendekat.
// wajah (1080x1920): disorot senter dari depan (sisi terang/gelap), wajah mendekat, senyum melebar, mata menyala berdenyut, tangan kuku hitam naik ke wajah.
const INK = '#050505', GAUN = '#dedad0', GAUN_D = '#aaa498', NODA = '#6a5a44', KULIT = '#d4d4cc', KULIT_D = '#94948c', RAMBUT = '#060606', HL = '#4a4a46', MERAH = '#ff2a1a';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const Kuku = ({x1, y1, x2, y2}: {x1: number; y1: number; x2: number; y2: number}) => <g><path d={`M${x1} ${y1} L${x2} ${y2}`} stroke="#dcdcd4" strokeWidth="13" strokeLinecap="round" /><path d={`M${x1} ${y1} L${x2} ${y2}`} stroke="#040404" strokeWidth="7" strokeLinecap="round" /></g>;

const Kuntilanak: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D);
  if (pose === 'wajah') {
    const s = 0.95 + ease(T) * 0.22; const glow = 0.45 + ease(T * 1.2) * 0.55 + 0.1 * Math.sin(f / 4); const grin = ease((T - 0.3) / 0.5); const up = ease((T - 0.15) / 0.5);
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <g transform={`translate(540 980) scale(${s}) rotate(${Math.sin(f / 18) * 2 + (Math.floor(f / 40) % 2 ? 3 : -2)}) translate(-540 -980)`}>
          <path d="M210 1960 Q150 900 320 480 Q540 290 760 480 Q930 900 870 1960 Z" fill={RAMBUT} stroke={HL} strokeWidth="8" />
          <path d="M360 560 Q540 430 720 560 Q780 860 680 1100 Q540 1210 400 1100 Q300 860 360 560 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
          <path d="M540 520 Q700 600 700 900 Q700 1080 620 1150 Q700 860 540 560 Z" fill="#000" opacity="0.4" />
          <ellipse cx="610" cy="790" rx="66" ry="44" fill="#120e0e" />
          <g opacity={glow}><circle cx="610" cy="792" r="62" fill={MERAH} opacity="0.32" /><circle cx="610" cy="796" r="22" fill={MERAH} /><circle cx="610" cy="798" r="8" fill="#200" /></g>
          <path d={`M${450 - grin * 30} 1000 Q540 ${1040 + grin * 30} ${640 + grin * 30} 990`} stroke="#1a0404" strokeWidth={12 + grin * 8} fill="none" strokeLinecap="round" />
          {grin > 0.3 && [0, 1, 2, 3, 4].map((i) => <path key={i} d={`M${470 + i * 34} ${1012 + Math.sin(i) * 6} v${14 * grin}`} stroke="#d8d4c8" strokeWidth="6" />)}
          <path d="M640 1000 l40 -30 M650 1012 l46 -10" stroke="#8a3a3a" strokeWidth="4" opacity={grin} />
          {/* poni panjang menutup mata */}
          <path d="M320 500 Q540 380 760 500 L760 640 Q700 600 660 760 L640 640 Q600 720 560 840 L548 640 Q500 760 470 880 L470 660 Q420 720 380 900 Q340 700 320 500 Z" fill={RAMBUT} />
          {[0, 1, 2, 3, 4, 5].map((i) => <path key={i} d={`M${380 + i * 60} 520 Q${380 + i * 60 + Math.sin(f / 12 + i) * 10} 700 ${370 + i * 62 + Math.sin(f / 10 + i) * 14} ${860 - (i % 2) * 120}`} stroke={HL} strokeWidth="4" fill="none" opacity="0.55" />)}
        </g>
        <g transform={`translate(0 ${(1 - up) * 500})`}>
          <path d="M140 1960 Q160 1560 230 1360 L360 1370 Q380 1600 340 1960 Z" fill={KULIT} stroke={INK} strokeWidth="8" />
          <path d="M120 1700 Q240 1620 360 1700" stroke={GAUN} strokeWidth="60" fill="none" />
          {[0, 1, 2, 3].map((i) => { const bx = 240 + i * 36, by = 1370, tx = 180 + i * 70, ty = 1170 - Math.abs(i - 1.5) * 50 + Math.sin(f / 5 + i) * 6; return <g key={i}>
            <path d={`M${bx} ${by} Q${(bx + tx) / 2 - 10} ${(by + ty) / 2} ${tx} ${ty}`} stroke={INK} strokeWidth="30" strokeLinecap="round" fill="none" />
            <path d={`M${bx} ${by} Q${(bx + tx) / 2 - 10} ${(by + ty) / 2} ${tx} ${ty}`} stroke={KULIT} strokeWidth="22" strokeLinecap="round" fill="none" />
            <circle cx={(bx + tx) / 2 - 5} cy={(by + ty) / 2} r="10" fill={KULIT_D} />
            <Kuku x1={tx} y1={ty} x2={tx - 10 + i * 8} y2={ty - 150} />
          </g>; })}
        </g>
      </svg>
    );
  }
  const s = 1 + ease((T - 0.3) / 0.6) * 0.14; const laugh = Math.sin(f * 1.1) * Math.max(0, Math.sin(f / 13)) * 5; const jerk = Math.floor(f / 40) % 2 ? -12 : 6; const w = Math.sin(f / 11);
  return (
    <svg width={640} height={1500} viewBox="0 0 640 1500">
      <g transform={`translate(320 1500) scale(${s}) translate(-320 -1500)`}>
        <ellipse cx="320" cy="1490" rx="150" ry="14" fill="#000" opacity="0.3" />
        <path d={`M214 340 Q${186 + w * 6} 700 ${208 + w * 10} 1000 L432 1000 Q${456 + w * 10} 700 426 340 Z`} fill={RAMBUT} stroke={HL} strokeWidth="6" />
        <path d={`M240 470 Q210 900 166 1480 L${210 + w * 8} 1462 L250 1490 L300 1464 L340 1494 L390 1462 L430 1488 L${474 + w * 8} 1480 Q430 900 400 470 Z`} fill={GAUN} stroke={INK} strokeWidth="8" />
        <path d="M176 1400 Q320 1420 466 1400 L474 1480 L430 1488 L390 1462 L340 1494 L300 1464 L250 1490 L210 1462 L166 1480 Z" fill={NODA} opacity="0.55" />
        <path d="M262 470 Q320 440 378 470 L370 530 Q320 510 270 530 Z" fill={GAUN_D} stroke={INK} strokeWidth="5" />
        {[280, 330, 380].map((x) => <path key={x} d={`M${x} 540 Q${x - 6} 1000 ${x - 16} 1460`} stroke={GAUN_D} strokeWidth="8" fill="none" />)}
        <g transform={`translate(0 ${laugh})`}>
          {[-1, 1].map((sd) => { const sx = 320 + sd * 82; return <g key={sd}><path d={`M${sx} 520 Q${sx + sd * 30} 760 ${sx + sd * 24} 980`} stroke={GAUN} strokeWidth="44" fill="none" strokeLinecap="round" /><path d={`M${sx} 520 Q${sx + sd * 30} 760 ${sx + sd * 24} 980`} stroke={INK} strokeWidth="4" fill="none" /><ellipse cx={sx + sd * 24} cy="1000" rx="20" ry="28" fill={KULIT} stroke={INK} strokeWidth="5" />{[-12, -4, 4, 12].map((d, j) => <g key={j}><path d={`M${sx + sd * 24 + d} 1022 L${sx + sd * 24 + d * 1.4} ${1090 + Math.sin(f / 3 + j) * 4}`} stroke={KULIT} strokeWidth="9" strokeLinecap="round" /><Kuku x1={sx + sd * 24 + d * 1.4} y1={1090 + Math.sin(f / 3 + j) * 4} x2={sx + sd * 24 + d * 1.6} y2={1150} /></g>)}</g>; })}
          <g transform={`rotate(${jerk} 320 460)`}>
            <ellipse cx="320" cy="390" rx="76" ry="94" fill={KULIT} stroke={INK} strokeWidth="7" />
            <path d="M272 440 Q320 470 368 436" stroke="#1a0404" strokeWidth="8" fill="none" />
            <path d="M240 330 Q320 260 400 330 L402 400 Q370 380 352 430 L340 380 Q320 410 304 450 L300 384 Q280 410 262 440 Z" fill={RAMBUT} stroke={HL} strokeWidth="4" />
            <g opacity={0.7 + 0.3 * Math.sin(f / 5)}><circle cx="340" cy="400" r="18" fill={MERAH} opacity="0.4" /><circle cx="340" cy="400" r="7" fill={MERAH} /></g>
            {[0, 1, 2].map((i) => <path key={i} d={`M${262 + i * 20} 350 Q${258 + i * 20 + w * 10} 620 ${248 + i * 22 + w * 16} 920`} stroke={HL} strokeWidth="4" fill="none" opacity="0.5" />)}
          </g>
        </g>
      </g>
    </svg>
  );
};
export default Kuntilanak;
