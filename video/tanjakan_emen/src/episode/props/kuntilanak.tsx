import React from 'react';
import type {AssetProps} from '../../engine/types';

// Kuntilanak Tanjakan Emen (desain baru): gaun putih panjang kusam bertali leher model kebaya lama, ujung gaun compang hingga aspal; rambut hitam lurus
// tebal terurai di depan bahu menutup separuh kanan wajah; kulit pucat disorot lampu mobil (bayangan tajam di belakang), mata merah menyala.
// berdiri (640x1500): KAKU di tengah jalan, hanya rambut & ujung gaun bergerak ditiup angin, kepala perlahan miring, mata berdenyut, makin dekat cepat (mobil mendekat).
// wajah (1080x1920): wajah melintas cepat (geser ke kiri seperti mobil lewat) tapi mata tetap menatap, sorot lampu berkedip di kulit, tangan kuku hitam terangkat.
const INK = '#050505', GAUN = '#e0ddd2', GAUN_D = '#a8a498', KULIT = '#dedad0', KULIT_D = '#9e9a90', RAMBUT = '#050505', HL = '#46463f', MERAH = '#ff2a1a';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const Kuku = ({x1, y1, x2, y2}: {x1: number; y1: number; x2: number; y2: number}) => <g><path d={`M${x1} ${y1} L${x2} ${y2}`} stroke="#dcdcd4" strokeWidth="13" strokeLinecap="round" /><path d={`M${x1} ${y1} L${x2} ${y2}`} stroke="#040404" strokeWidth="7" strokeLinecap="round" /></g>;

const Kuntilanak: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const w = Math.sin(f / 7);
  if (pose === 'wajah') {
    const dx = 120 - ease(T) * 240; const s = 1 + ease(T) * 0.18; const glow = 0.5 + ease(T) * 0.5 + 0.1 * Math.sin(f / 3); const kedip = 0.8 + 0.2 * Math.sin(f * 1.7);
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <g transform={`translate(${540 + dx} 980) scale(${s}) translate(-540 -980)`} opacity={kedip}>
          <path d="M220 1960 Q160 900 330 480 Q540 300 750 480 Q920 900 860 1960 Z" fill={RAMBUT} stroke={HL} strokeWidth="8" />
          <path d="M370 570 Q540 440 710 570 Q760 850 670 1090 Q540 1190 410 1090 Q320 850 370 570 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
          <path d="M410 1090 Q540 1150 670 1090 L640 1160 Q540 1200 440 1160 Z" fill="#000" opacity="0.25" />
          <ellipse cx="460" cy="800" rx="70" ry="46" fill="#121212" />
          <g opacity={glow}><circle cx="460" cy="802" r="64" fill={MERAH} opacity="0.32" /><circle cx="460" cy="806" r="22" fill={MERAH} /><circle cx="460" cy="808" r="8" fill="#200" /></g>
          <path d="M500 860 L486 950 L520 950" stroke={KULIT_D} strokeWidth="8" fill="none" />
          <path d="M450 1030 Q500 1050 560 1030" stroke="#2a0a0a" strokeWidth="10" fill="none" />
          <path d="M540 470 Q600 700 620 1000 Q650 1400 600 1960 L860 1960 Q920 900 750 480 Q640 420 540 470 Z" fill={RAMBUT} />
          {[0, 1, 2, 3].map((i) => <path key={i} d={`M${570 + i * 30} 500 Q${600 + i * 30 + w * 10} 1000 ${580 + i * 34 + w * 16} 1700`} stroke={HL} strokeWidth="4" fill="none" opacity="0.55" />)}
        </g>
        <g transform={`translate(${dx * 0.6} ${(1 - ease(T * 1.5)) * 400})`}>
          <path d="M120 1960 Q150 1500 240 1320 L360 1330 Q370 1600 330 1960 Z" fill={KULIT} stroke={INK} strokeWidth="8" />
          {[0, 1, 2, 3].map((i) => { const bx = 250 + i * 32, by = 1330, tx = 190 + i * 66, ty = 1140 - Math.abs(i - 1.5) * 40 + Math.sin(f / 4 + i) * 6; return <g key={i}>
            <path d={`M${bx} ${by} Q${(bx + tx) / 2} ${(by + ty) / 2} ${tx} ${ty}`} stroke={INK} strokeWidth="28" strokeLinecap="round" fill="none" /><path d={`M${bx} ${by} Q${(bx + tx) / 2} ${(by + ty) / 2} ${tx} ${ty}`} stroke={KULIT} strokeWidth="20" strokeLinecap="round" fill="none" />
            <Kuku x1={tx} y1={ty} x2={tx - 8 + i * 6} y2={ty - 140} />
          </g>; })}
        </g>
        {Array.from({length: 8}, (_, i) => <rect key={'s' + i} x={((i * 157 + f * 90) % 1400) - 200} y={150 + i * 220} width="260" height="5" fill="#ffe6a8" opacity="0.2" />)}
      </svg>
    );
  }
  const s = 1 + ease((T - 0.2) / 0.7) * 0.35; const tilt = -ease(T / 0.8) * 14;
  return (
    <svg width={640} height={1500} viewBox="0 0 640 1500">
      <g transform={`translate(320 1500) scale(${s}) translate(-320 -1500)`}>
        <ellipse cx="320" cy="1490" rx="150" ry="14" fill="#000" opacity="0.4" />
        <path d={`M236 480 Q210 900 176 1450 L${216 + w * 10} 1470 L258 1446 L300 1480 L344 1446 L388 1478 L428 1448 L${470 + w * 12} 1466 Q432 900 404 480 Z`} fill={GAUN} stroke={INK} strokeWidth="8" />
        <path d="M282 480 L320 560 L358 480" fill="none" stroke={GAUN_D} strokeWidth="10" />
        {[280, 320, 360].map((x) => <path key={x} d={`M${x} 560 Q${x - 6} 1000 ${x - 14} 1440`} stroke={GAUN_D} strokeWidth="8" fill="none" />)}
        {[-1, 1].map((sd) => { const sx = 320 + sd * 84; return <g key={sd}><path d={`M${sx} 510 Q${sx + sd * 22} 760 ${sx + sd * 16} 990`} stroke={GAUN} strokeWidth="42" strokeLinecap="round" fill="none" /><path d={`M${sx} 510 Q${sx + sd * 22} 760 ${sx + sd * 16} 990`} stroke={INK} strokeWidth="4" fill="none" /><ellipse cx={sx + sd * 16} cy="1010" rx="19" ry="27" fill={KULIT} stroke={INK} strokeWidth="5" />{[-11, -4, 3, 10].map((d, j) => <Kuku key={j} x1={sx + sd * 16 + d} y1={1032} x2={sx + sd * 16 + d * 1.5} y2={1110} />)}</g>; })}
        <g transform={`rotate(${tilt} 320 470)`}>
          <ellipse cx="320" cy="400" rx="76" ry="94" fill={KULIT} stroke={INK} strokeWidth="7" />
          <g opacity={0.65 + 0.35 * Math.sin(f / 4)}><circle cx="296" cy="402" r="20" fill={MERAH} opacity="0.4" /><circle cx="296" cy="402" r="8" fill={MERAH} /></g>
          <path d="M320 300 Q400 300 406 380 L420 980 Q400 990 380 980 L360 560 Q350 450 326 380 Z" fill={RAMBUT} stroke={HL} strokeWidth="4" />
          <path d="M316 300 Q244 302 236 380 L226 720 L262 720 L270 470 Q280 380 314 330 Z" fill={RAMBUT} stroke={HL} strokeWidth="4" />
          {[0, 1, 2].map((i) => <path key={i} d={`M${370 + i * 12} 360 Q${376 + i * 12 + w * 12} 700 ${374 + i * 14 + w * 20} 980`} stroke={HL} strokeWidth="4" fill="none" opacity="0.6" />)}
        </g>
      </g>
    </svg>
  );
};
export default Kuntilanak;
