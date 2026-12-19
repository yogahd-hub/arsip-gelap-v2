import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#050505';
const BULU = '#1e1612', BULU_L = '#3a2c22', KULIT = '#2a201a';

// Genderuwo: makhluk sangat tinggi besar, membungkuk, kulit gelap berbulu lebat kusut, lengan panjang sampai lutut,
// alis tebal menonjol, mata merah menyala, taring kecil. pose: berdiri (default, seluruh badan)
// | cakar (ECU bahu berbulu + tangan bercakar panjang mencengkeram tepi dinding; tepi dinding ada di latar x≈540)
const Bulu: React.FC<{d: string; n: number; x0: number; y0: number; w: number; h: number; f: number}> = ({n, x0, y0, w, h, f}) => (
  <g>{Array.from({length: n}, (_, i) => { const x = x0 + ((i * 97) % w), y = y0 + ((i * 53) % h); return <path key={i} d={`M${x} ${y} q${6 + Math.sin(f / 15 + i) * 4} 22 ${-4 + (i % 3) * 4} 46`} stroke={i % 2 ? BULU_L : '#120c0a'} strokeWidth="5" fill="none" strokeLinecap="round" />; })}</g>
);
const Genderuwo: React.FC<AssetProps> = ({frame: f, pose}) => {
  const glow = 0.65 + 0.35 * Math.sin(f / 6);
  const breathe = Math.sin(f / 20) * 6;
  if (pose === 'cakar') {
    return (
      <svg width={1080} height={1200} viewBox="0 0 1080 1200">
        <defs><radialGradient id="gd-e" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#ff2a1a" /><stop offset="1" stopColor="#ff2a1a" stopOpacity="0" /></radialGradient></defs>
        {/* bahu berbulu besar dari kanan */}
        <g transform={`translate(0 ${breathe})`}>
          <path d="M1120 1200 Q700 1180 640 900 Q620 620 820 460 Q980 360 1120 400 Z" fill={BULU} stroke={INK} strokeWidth="12" />
          <Bulu d="" n={70} x0={660} y0={440} w={440} h={720} f={f} />
          <path d="M700 560 Q780 480 900 470" stroke={BULU_L} strokeWidth="14" fill="none" opacity="0.6" />
        </g>
        {/* lengan ke tangan di tepi dinding */}
        <path d="M760 820 Q640 760 560 640" stroke={BULU} strokeWidth="130" fill="none" strokeLinecap="round" />
        <Bulu d="" n={30} x0={560} y0={600} w={220} h={220} f={f} />
        {/* telapak di tepi + jari melingkar ke dinding kiri dengan cakar panjang */}
        <path d="M600 520 Q520 500 470 560 L470 760 Q520 800 600 760 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
        {[0, 1, 2, 3].map((i) => {
          const y = 540 + i * 62;
          return <g key={i}>
            <path d={`M490 ${y} Q400 ${y - 10} 360 ${y + 20}`} stroke={KULIT} strokeWidth="40" fill="none" strokeLinecap="round" />
            <path d={`M490 ${y} Q400 ${y - 10} 360 ${y + 20}`} stroke={INK} strokeWidth="50" fill="none" strokeLinecap="round" opacity="0.25" />
            <path d={`M362 ${y + 20} Q300 ${y + 34} 250 ${y + 90}`} stroke="#d8d0b8" strokeWidth="14" fill="none" strokeLinecap="round" />
          </g>;
        })}
        <Bulu d="" n={14} x0={480} y0={510} w={110} h={260} f={f} />
      </svg>
    );
  }
  return (
    <svg width={640} height={1220} viewBox="0 0 640 1220">
      <defs><radialGradient id="gd-e2" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#ff2a1a" /><stop offset="1" stopColor="#ff2a1a" stopOpacity="0" /></radialGradient></defs>
      <ellipse cx="320" cy="1205" rx="220" ry="18" fill="#000" opacity="0.5" />
      <g transform={`translate(0 ${breathe * 0.5})`}>
        {/* kaki */}
        <path d="M200 860 L180 1200 H280 L300 880 Z M440 860 L460 1200 H360 L340 880 Z" fill={BULU} stroke={INK} strokeWidth="9" />
        {/* badan membungkuk lebar */}
        <path d="M120 900 Q80 560 180 380 Q320 300 460 380 Q560 560 520 900 Q320 960 120 900 Z" fill={BULU} stroke={INK} strokeWidth="10" />
        <Bulu d="" n={90} x0={110} y0={380} w={420} h={520} f={f} />
        {/* lengan panjang menjuntai sampai lutut */}
        <path d="M170 420 Q70 640 80 940" stroke={BULU} strokeWidth="92" fill="none" strokeLinecap="round" />
        <path d="M470 420 Q570 640 560 940" stroke={BULU} strokeWidth="92" fill="none" strokeLinecap="round" />
        <Bulu d="" n={24} x0={40} y0={480} w={100} h={440} f={f} /><Bulu d="" n={24} x0={510} y0={480} w={100} h={440} f={f} />
        {[[80, 980], [560, 980]].map(([x, y], i) => <g key={i}>{[-30, -10, 10, 30].map((dx, j) => <path key={j} d={`M${x + dx} ${y - 30} L${x + dx * 1.3} ${y + 60}`} stroke="#d8d0b8" strokeWidth="9" strokeLinecap="round" />)}</g>)}
        {/* kepala besar menunduk ke depan */}
        <path d="M200 330 Q190 140 320 120 Q450 140 440 330 Q430 420 320 440 Q210 420 200 330 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
        <path d="M180 240 Q200 100 320 90 Q440 100 460 240 Q420 170 320 165 Q220 170 180 240 Z" fill={BULU} />
        <Bulu d="" n={22} x0={190} y0={90} w={260} h={120} f={f} />
        {/* alis menonjol + mata merah */}
        <path d="M220 250 Q270 220 310 252 M330 252 Q370 220 420 250" stroke="#0a0606" strokeWidth="20" fill="none" strokeLinecap="round" />
        <circle cx="268" cy="276" r="40" fill="url(#gd-e2)" opacity={glow} /><circle cx="372" cy="276" r="40" fill="url(#gd-e2)" opacity={glow} />
        <ellipse cx="268" cy="276" rx="17" ry="11" fill="#ff3a22" /><ellipse cx="372" cy="276" rx="17" ry="11" fill="#ff3a22" />
        <path d="M300 320 Q320 340 340 320" stroke="#0a0606" strokeWidth="8" fill="none" />
        <path d="M250 372 Q320 396 390 372 Q370 410 320 412 Q270 410 250 372 Z" fill="#0a0404" stroke={INK} strokeWidth="6" />
        <path d="M272 378 L282 404 L292 380 M348 380 L358 404 L368 378" fill="#e8e0c8" stroke={INK} strokeWidth="3" />
      </g>
    </svg>
  );
};
export default Genderuwo;
