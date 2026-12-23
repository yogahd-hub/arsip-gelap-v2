import React from 'react';
import type {AssetProps} from '../../engine/types';

// Kuntilanak Kaliwungu (desain baru): gaun putih panjang kusam berlengan lebar menjuntai hingga lutut, ikat pinggang kain, rambut hitam lurus sangat panjang
// hingga menyentuh rel, menutup sisi kiri wajah; kulit pucat kekuningan terkena lampu peron, mata merah menyala.
// berdiri (640x1500): kaku, kepala menoleh PELAN mengikuti langkah (rotasi & geser), rambut ujung bergoyang, lengan baju berkibar, melayang turun-naik halus.
// wajah (1080x1920): wajah menoleh pelan dari samping ke depan (3/4 → lurus), mata makin menyala, tangan kuku hitam mencengkeram rambut sendiri.
const INK = '#050505', GAUN = '#dcd8cc', GAUN_D = '#a6a296', KULIT = '#d8d4c0', KULIT_D = '#9a967e', RAMBUT = '#060606', HL = '#4a4a44', MERAH = '#ff2a1a';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const Kuku = ({x1, y1, x2, y2}: {x1: number; y1: number; x2: number; y2: number}) => <g><path d={`M${x1} ${y1} L${x2} ${y2}`} stroke="#dcdad0" strokeWidth="13" strokeLinecap="round" /><path d={`M${x1} ${y1} L${x2} ${y2}`} stroke="#040404" strokeWidth="7" strokeLinecap="round" /></g>;

const Kuntilanak: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D);
  if (pose === 'wajah') {
    const turn = ease((T - 0.1) / 0.6); const s = 0.95 + ease(T) * 0.2; const glow = 0.4 + turn * 0.6 + 0.1 * Math.sin(f / 4); const dx = (1 - turn) * 160;
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <g transform={`translate(540 1000) scale(${s}) translate(-540 -1000)`}>
          <path d="M200 1960 Q140 900 320 480 Q540 290 760 480 Q940 900 880 1960 Z" fill={RAMBUT} stroke={HL} strokeWidth="8" />
          <g transform={`translate(${dx} 0) scale(${0.75 + turn * 0.25} 1)`} style={{transformOrigin: '540px 860px'}}>
            <path d="M370 570 Q540 440 710 570 Q760 850 670 1090 Q540 1190 410 1090 Q320 850 370 570 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
            <ellipse cx="610" cy="800" rx="70" ry="46" fill="#121010" />
            <g opacity={glow}><circle cx="610" cy="802" r="64" fill={MERAH} opacity="0.32" /><circle cx="610" cy="806" r="22" fill={MERAH} /><circle cx="610" cy="808" r="8" fill="#200" /></g>
            <ellipse cx="460" cy="800" rx="60" ry="40" fill="#121010" opacity={turn} /><g opacity={glow * turn}><circle cx="460" cy="804" r="18" fill={MERAH} /></g>
            <path d="M540 860 L524 950 L560 950" stroke={KULIT_D} strokeWidth="8" fill="none" />
            <path d="M490 1030 Q540 1050 600 1028" stroke="#2a0a0a" strokeWidth="10" fill="none" />
          </g>
          <path d="M320 480 Q420 520 440 760 Q450 1100 380 1960 L200 1960 Q140 900 320 480 Z" fill={RAMBUT} />
          {[0, 1, 2, 3].map((i) => <path key={i} d={`M${340 + i * 22} 520 Q${370 + i * 20 + Math.sin(f / 14 + i) * 8} 1000 ${330 + i * 24 + Math.sin(f / 11 + i) * 12} 1700`} stroke={HL} strokeWidth="4" fill="none" opacity="0.55" />)}
        </g>
        <g transform={`translate(0 ${(1 - ease(T * 1.6)) * 300})`}>
          {[0, 1, 2, 3].map((i) => { const bx = 900 + i * 10, by = 1500, tx = 760 + i * 40, ty = 1300 + i * 40 + Math.sin(f / 5 + i) * 5; return <g key={i}>
            <path d={`M${bx} ${by} Q${(bx + tx) / 2} ${(by + ty) / 2 + 30} ${tx} ${ty}`} stroke={INK} strokeWidth="28" strokeLinecap="round" fill="none" />
            <path d={`M${bx} ${by} Q${(bx + tx) / 2} ${(by + ty) / 2 + 30} ${tx} ${ty}`} stroke={KULIT} strokeWidth="20" strokeLinecap="round" fill="none" />
            <Kuku x1={tx} y1={ty} x2={tx - 110} y2={ty - 40} />
          </g>; })}
          <path d="M880 1960 Q880 1600 920 1480 L1100 1500 L1100 1960 Z" fill={GAUN} stroke={INK} strokeWidth="8" />
        </g>
      </svg>
    );
  }
  const fl = Math.sin(f / 22) * 8; const look = ease((T - 0.2) / 0.6); const s = 1 + ease((T - 0.4) / 0.5) * 0.1;
  return (
    <svg width={640} height={1500} viewBox="0 0 640 1500">
      <g transform={`translate(320 1500) scale(${s}) translate(-320 -1500) translate(0 ${fl - 16})`}>
        <ellipse cx="320" cy="1490" rx="140" ry="14" fill="#000" opacity="0.25" />
        <path d={`M210 340 Q180 800 196 1440 L${250 + Math.sin(f / 10) * 8} 1480 L300 1440 Q290 900 280 360 Z`} fill={RAMBUT} stroke={HL} strokeWidth="5" />
        <path d="M240 480 Q214 900 186 1450 L230 1430 L270 1456 L320 1430 L370 1456 L410 1430 L454 1450 Q426 900 400 480 Z" fill={GAUN} stroke={INK} strokeWidth="8" />
        <rect x="236" y="820" width="168" height="28" fill={GAUN_D} stroke={INK} strokeWidth="5" />
        {[-1, 1].map((sd) => { const sx = 320 + sd * 80; return <g key={sd}><path d={`M${sx} 500 Q${sx + sd * 60} 700 ${sx + sd * 40 + Math.sin(f / 9 + sd) * 10} 980 L${sx + sd * 90 + Math.sin(f / 8 + sd) * 14} 1010 L${sx - sd * 10} 960 Q${sx - sd * 10} 700 ${sx - sd * 20} 520 Z`} fill={GAUN} stroke={INK} strokeWidth="6" />
          <ellipse cx={sx + sd * 30} cy="1000" rx="18" ry="24" fill={KULIT} stroke={INK} strokeWidth="5" />{[-10, 0, 10].map((d, j) => <Kuku key={j} x1={sx + sd * 30 + d} y1={1020} x2={sx + sd * 30 + d * 1.5 + Math.sin(f / 3 + j) * 3} y2={1090} />)}</g>; })}
        <g transform={`translate(${look * 16} 0) rotate(${look * 18 - 8} 320 470)`}>
          <ellipse cx="320" cy="400" rx="74" ry="92" fill={KULIT} stroke={INK} strokeWidth="7" />
          <g opacity={0.65 + 0.35 * Math.sin(f / 5)}><circle cx="346" cy="404" r="20" fill={MERAH} opacity="0.35" /><circle cx="346" cy="404" r="8" fill={MERAH} /></g>
          <path d="M318 304 Q244 300 236 380 L224 900 L296 900 L300 500 Q300 400 318 360 Z" fill={RAMBUT} stroke={HL} strokeWidth="4" />
          <path d="M322 304 Q398 300 404 380 L398 480 Q380 400 340 340 Z" fill={RAMBUT} />
          {[0, 1].map((i) => <path key={i} d={`M${250 + i * 26} 340 Q${244 + i * 26 + Math.sin(f / 15 + i) * 6} 640 ${238 + i * 28 + Math.sin(f / 12 + i) * 10} 900`} stroke={HL} strokeWidth="4" fill="none" opacity="0.6" />)}
        </g>
      </g>
    </svg>
  );
};
export default Kuntilanak;
