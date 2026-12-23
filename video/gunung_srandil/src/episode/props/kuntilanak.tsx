import React from 'react';
import type {AssetProps} from '../../engine/types';

// Kuntilanak Srandil (desain baru): gaun putih kusam bernoda hijau lumut di ujung, lengan panjang compang-camping, rambut hitam lurus
// sangat panjang terbelah di tengah menutup separuh wajah, kulit pucat kehijauan, mata merah, kuku hitam panjang bergaris terang.
// berdiri (640x1500): GAUN DIAM (sesuai naskah) — yang bergerak: kepala miring pelan lalu menyentak, jari berkedut, mata menyala berdenyut,
//   sedikit melayang naik-turun, perlahan mendekat. wajah (1080x1920): wajah mendekat, mata makin terang, kuku menekan & menggeser di akar.
const INK = '#050605', GAUN = '#dcdad0', GAUN_D = '#a6a498', NODA = '#5a6a44', KULIT = '#cdd4c6', KULIT_D = '#8e968a', RAMBUT = '#060708', HL = '#4a504a', MERAH = '#ff2a1a';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const Kuku = ({x1, y1, x2, y2}: {x1: number; y1: number; x2: number; y2: number}) => <g><path d={`M${x1} ${y1} L${x2} ${y2}`} stroke="#d6dccf" strokeWidth="13" strokeLinecap="round" /><path d={`M${x1} ${y1} L${x2} ${y2}`} stroke="#050404" strokeWidth="7" strokeLinecap="round" /></g>;

const Kuntilanak: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D);
  if (pose === 'wajah') {
    const s = 0.94 + ease(T) * 0.22; const glow = 0.45 + ease(T * 1.2) * 0.55 + 0.1 * Math.sin(f / 4); const press = ease((T - 0.2) / 0.6);
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <g transform={`translate(540 960) scale(${s}) rotate(${-4 + Math.sin(f / 22) * 2}) translate(-540 -960)`}>
          <path d="M230 1920 Q170 900 330 470 Q540 280 750 470 Q910 900 850 1920 Z" fill={RAMBUT} stroke={HL} strokeWidth="8" />
          <path d="M380 580 Q540 450 700 580 Q750 860 660 1080 Q540 1180 420 1080 Q330 860 380 580 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
          <path d="M420 1080 Q470 1110 540 1110" stroke={KULIT_D} strokeWidth="8" fill="none" />
          <ellipse cx="610" cy="800" rx="74" ry="50" fill="#101410" />
          <g opacity={glow}><circle cx="610" cy="802" r="66" fill={MERAH} opacity="0.3" /><circle cx="610" cy="806" r="24" fill={MERAH} /><circle cx="610" cy="808" r="9" fill="#200" /></g>
          <path d="M560 860 L546 950 L578 950" stroke={KULIT_D} strokeWidth="8" fill="none" />
          <path d={`M500 1020 Q560 ${1004 - Math.abs(Math.sin(f / 5)) * 6} 630 1016 Q600 1046 560 1050 Q520 1046 500 1020 Z`} fill="#0e0606" stroke={INK} strokeWidth="6" />
          {/* belahan rambut tengah menutup separuh kiri wajah */}
          <path d="M540 470 Q500 700 470 1000 Q440 1300 360 1920 L230 1920 Q240 1000 380 560 Z" fill={RAMBUT} />
          {[0, 1, 2, 3].map((i) => <path key={i} d={`M${520 - i * 26} 500 Q${500 - i * 26 + Math.sin(f / 16 + i) * 8} 900 ${470 - i * 30 + Math.sin(f / 13 + i) * 12} 1500`} stroke={HL} strokeWidth="5" fill="none" opacity="0.6" />)}
          <g opacity={glow * 0.7}><circle cx="470" cy="806" r="18" fill={MERAH} opacity="0.5" /></g>
        </g>
        {/* tangan kiri bawah: jari renggang + ruas, kuku menekan akar */}
        <g transform={`translate(${-30 + press * 30} ${press * 60})`}>
          <path d="M790 1920 Q820 1500 860 1300 L980 1310 Q1000 1600 960 1920 Z" fill={KULIT} stroke={INK} strokeWidth="8" />
          <path d="M800 1700 Q860 1600 960 1700" stroke={GAUN_D} strokeWidth="40" fill="none" />
          {[0, 1, 2, 3].map((i) => { const bx = 850 + i * 36, by = 1310, tx = 760 + i * 80, ty = 1120 - Math.abs(i - 1.5) * 50 + Math.sin(f / 5 + i) * 6, nx = tx - 10 + i * 6, ny = ty - 150; return <g key={i}>
            <path d={`M${bx} ${by} Q${(bx + tx) / 2 + 20} ${(by + ty) / 2} ${tx} ${ty}`} stroke={INK} strokeWidth="32" strokeLinecap="round" fill="none" />
            <path d={`M${bx} ${by} Q${(bx + tx) / 2 + 20} ${(by + ty) / 2} ${tx} ${ty}`} stroke={KULIT} strokeWidth="24" strokeLinecap="round" fill="none" />
            <circle cx={(bx + tx) / 2 + 10} cy={(by + ty) / 2} r="11" fill={KULIT_D} />
            <Kuku x1={tx} y1={ty} x2={nx} y2={ny} />
          </g>; })}
        </g>
      </svg>
    );
  }
  const fl = Math.sin(f / 22) * 10; const s = 1 + ease((T - 0.35) / 0.55) * 0.12; const tilt = T < 0.6 ? -ease(T / 0.6) * 14 : (Math.floor(f / 9) % 2 ? 6 : -10);
  return (
    <svg width={640} height={1500} viewBox="0 0 640 1500">
      <g transform={`translate(320 1500) scale(${s}) translate(-320 -1500) translate(0 ${fl - 20})`}>
        <ellipse cx="320" cy="1490" rx="140" ry="14" fill="#000" opacity="0.25" />
        <path d="M222 340 Q190 700 212 1000 L430 1000 Q452 700 420 340 Z" fill={RAMBUT} stroke={HL} strokeWidth="6" />
        <path d="M236 500 Q206 900 176 1460 L216 1440 L250 1468 L292 1442 L330 1470 L372 1442 L414 1466 L466 1460 Q436 900 404 500 Z" fill={GAUN} stroke={INK} strokeWidth="8" />
        <path d="M176 1460 L216 1440 L250 1468 L292 1442 L330 1470 L372 1442 L414 1466 L466 1460 L456 1380 Q320 1400 186 1380 Z" fill={NODA} opacity="0.6" />
        {[280, 330, 380].map((x) => <path key={x} d={`M${x} 520 Q${x - 10} 1000 ${x - 20} 1450`} stroke={GAUN_D} strokeWidth="8" fill="none" />)}
        {[-1, 1].map((sd) => { const sx = 320 + sd * 84; return <g key={sd}>
          <path d={`M${sx} 520 Q${sx + sd * 50} 740 ${sx + sd * 40} 930 L${sx + sd * 70} 980 L${sx + sd * 20} 960 L${sx + sd * 30} 1000 L${sx - sd * 10} 950`} fill={GAUN} stroke={INK} strokeWidth="6" />
          <ellipse cx={sx + sd * 26} cy="990" rx="22" ry="30" fill={KULIT} stroke={INK} strokeWidth="5" />
          {[-12, -4, 4, 12].map((d, j) => <Kuku key={j} x1={sx + sd * 26 + d} y1={1012} x2={sx + sd * 26 + d * 1.8 + Math.sin(f / 3 + j) * 3} y2={1100 + Math.abs(d) * -1} />)}
        </g>; })}
        <g transform={`rotate(${tilt} 320 480)`}>
          <ellipse cx="320" cy="400" rx="76" ry="94" fill={KULIT} stroke={INK} strokeWidth="7" />
          <g opacity={0.65 + 0.35 * Math.sin(f / 5)}><circle cx="348" cy="410" r="22" fill={MERAH} opacity="0.35" /><circle cx="348" cy="410" r="9" fill={MERAH} /></g>
          <path d="M318 300 Q250 300 238 380 Q226 470 244 560 L306 560 Q300 470 316 380 Z" fill={RAMBUT} />
          <path d="M322 300 Q390 300 402 380 L410 560 L380 560 Q388 430 360 360 Q340 330 322 320 Z" fill={RAMBUT} />
          {[0, 1, 2].map((i) => <path key={i} d={`M${262 + i * 14} 330 Q${258 + i * 14} 600 ${246 + i * 16} 900`} stroke={HL} strokeWidth="4" fill="none" opacity="0.6" />)}
        </g>
      </g>
    </svg>
  );
};
export default Kuntilanak;
