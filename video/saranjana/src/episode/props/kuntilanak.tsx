import React from 'react';
import type {AssetProps} from '../../engine/types';

// Kuntilanak Saranjana (desain baru): gaun putih panjang BASAH embun — kain menempel, garis basah gelap & tetesan air jatuh dari ujung gaun dan rambut;
// rambut hitam lurus menjuntai ke DEPAN menutup hampir seluruh wajah, satu mata merah mengintip di celah; lengan lurus menggantung, jari panjang.
// berdiri (640x1500): kepala perlahan miring lalu tegak menyentak, bahu naik-turun, tetesan jatuh, ujung rambut bergoyang, melayang pelan mendekat.
// wajah (1080x1920): wajah di kiri bawah, telapak tangan kanan menempel datar di batu (kuku hitam bergaris terang menggeser), mata menyala makin terang.
const INK = '#050608', GAUN = '#d6dade', GAUN_W = '#9aa4ae', KULIT = '#c8d0d4', KULIT_D = '#8a949a', RAMBUT = '#050608', HL = '#46505a', MERAH = '#ff2a1a', AIR = '#cfe0f0';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const Kuku = ({x1, y1, x2, y2}: {x1: number; y1: number; x2: number; y2: number}) => <g><path d={`M${x1} ${y1} L${x2} ${y2}`} stroke="#d8e0e4" strokeWidth="13" strokeLinecap="round" /><path d={`M${x1} ${y1} L${x2} ${y2}`} stroke="#040404" strokeWidth="7" strokeLinecap="round" /></g>;
const Tetes: React.FC<{f: number; xs: number[]; y0: number; h: number}> = ({f, xs, y0, h}) => <g>{xs.map((x, i) => { const p = ((f / 18) + i * 0.37) % 1; return <ellipse key={i} cx={x} cy={y0 + p * h} rx="4" ry="9" fill={AIR} opacity={0.7 * (1 - p)} />; })}</g>;

const Kuntilanak: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D);
  if (pose === 'wajah') {
    const s = 0.95 + ease(T) * 0.2; const glow = 0.45 + ease(T * 1.2) * 0.55 + 0.1 * Math.sin(f / 4); const slide = ease((T - 0.2) / 0.6) * 80;
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <g transform={`translate(0 ${slide})`}>
          <path d="M1120 760 Q920 760 820 860 L760 1100 L1120 1160 Z" fill={KULIT} stroke={INK} strokeWidth="8" />
          {[0, 1, 2, 3].map((i) => { const bx = 840 + i * 10, by = 880 + i * 60, tx = 620 + i * 20 + Math.sin(f / 6 + i) * 4, ty = 640 + i * 110; return <g key={i}>
            <path d={`M${bx} ${by} Q${(bx + tx) / 2} ${(by + ty) / 2 - 20} ${tx} ${ty}`} stroke={INK} strokeWidth="30" strokeLinecap="round" fill="none" />
            <path d={`M${bx} ${by} Q${(bx + tx) / 2} ${(by + ty) / 2 - 20} ${tx} ${ty}`} stroke={KULIT} strokeWidth="22" strokeLinecap="round" fill="none" />
            <circle cx={(bx + tx) / 2} cy={(by + ty) / 2 - 10} r="10" fill={KULIT_D} />
            <Kuku x1={tx} y1={ty} x2={tx - 130} y2={ty - 30 + i * 10} />
          </g>; })}
        </g>
        <g transform={`translate(420 1150) scale(${s}) rotate(${-6 + Math.sin(f / 20) * 2}) translate(-420 -1150)`}>
          <path d="M120 1960 Q60 1000 230 640 Q420 460 610 640 Q760 1000 720 1960 Z" fill={RAMBUT} stroke={HL} strokeWidth="8" />
          <path d="M270 760 Q420 620 570 760 Q620 1020 540 1220 Q420 1310 300 1220 Q220 1020 270 760 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
          <ellipse cx="490" cy="960" rx="64" ry="44" fill="#101418" />
          <g opacity={glow}><circle cx="490" cy="962" r="60" fill={MERAH} opacity="0.32" /><circle cx="490" cy="966" r="22" fill={MERAH} /><circle cx="490" cy="968" r="8" fill="#200" /></g>
          <path d="M470 1150 Q510 1140 550 1156" stroke="#2a0a0a" strokeWidth="10" fill="none" />
          {/* tirai rambut basah menutup sebagian besar wajah */}
          <path d="M240 660 Q300 900 330 1300 Q350 1600 300 1960 L120 1960 Q60 1000 240 660 Z" fill={RAMBUT} />
          <path d="M420 640 Q400 900 430 1150 Q450 1400 420 1960 L340 1960 Q380 1300 330 1000 Q300 800 330 680 Z" fill={RAMBUT} />
          {[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M${330 + i * 20} 700 Q${340 + i * 18 + Math.sin(f / 14 + i) * 6} 1100 ${330 + i * 22} 1700`} stroke={HL} strokeWidth="4" fill="none" opacity="0.55" />)}
          <Tetes f={f} xs={[360, 400, 300, 440]} y0={1200} h={600} />
        </g>
      </svg>
    );
  }
  const fl = Math.sin(f / 24) * 8; const s = 1 + ease((T - 0.3) / 0.6) * 0.12; const tilt = T < 0.7 ? -ease(T / 0.7) * 16 : 2; const sh = Math.sin(f / 9) * 3;
  return (
    <svg width={640} height={1500} viewBox="0 0 640 1500">
      <g transform={`translate(320 1500) scale(${s}) translate(-320 -1500) translate(0 ${fl - 16})`}>
        <ellipse cx="320" cy="1490" rx="140" ry="14" fill="#000" opacity="0.25" />
        <path d="M232 500 Q214 900 200 1460 L250 1446 L300 1470 L350 1446 L400 1470 L446 1458 Q430 900 408 500 Z" fill={GAUN} stroke={INK} strokeWidth="8" />
        {[250, 290, 330, 370, 410].map((x, i) => <path key={x} d={`M${x} 540 Q${x - 6 + (i % 2) * 8} 1000 ${x - 10} 1450`} stroke={GAUN_W} strokeWidth={8 + (i % 2) * 4} fill="none" />)}
        <Tetes f={f} xs={[220, 270, 330, 390, 440]} y0={1460} h={60} />
        <g transform={`translate(0 ${sh})`}>
          {[-1, 1].map((sd) => { const sx = 320 + sd * 82; return <g key={sd}>
            <path d={`M${sx} 520 Q${sx + sd * 26} 760 ${sx + sd * 22} 990`} stroke={GAUN} strokeWidth="44" fill="none" strokeLinecap="round" /><path d={`M${sx} 520 Q${sx + sd * 26} 760 ${sx + sd * 22} 990`} stroke={INK} strokeWidth="4" fill="none" />
            <ellipse cx={sx + sd * 22} cy="1010" rx="20" ry="28" fill={KULIT} stroke={INK} strokeWidth="5" />
            {[-12, -4, 4, 12].map((d, j) => <g key={j}><path d={`M${sx + sd * 22 + d} 1032 L${sx + sd * 22 + d * 1.5} ${1110 + Math.sin(f / 4 + j) * 4}`} stroke={KULIT} strokeWidth="9" strokeLinecap="round" /><Kuku x1={sx + sd * 22 + d * 1.5} y1={1110 + Math.sin(f / 4 + j) * 4} x2={sx + sd * 22 + d * 1.7} y2={1170} /></g>)}
          </g>; })}
          <g transform={`rotate(${tilt} 320 470)`}>
            <ellipse cx="320" cy="400" rx="74" ry="92" fill={KULIT} stroke={INK} strokeWidth="7" />
            <g opacity={0.7 + 0.3 * Math.sin(f / 5)}><circle cx="344" cy="400" r="20" fill={MERAH} opacity="0.35" /><circle cx="344" cy="400" r="8" fill={MERAH} /></g>
            <path d="M240 330 Q320 280 400 330 Q408 420 392 560 L370 900 L342 560 Q350 440 334 430 Q322 470 300 560 L272 900 L248 560 Q232 420 240 330 Z" fill={RAMBUT} stroke={HL} strokeWidth="5" />
            {[0, 1, 2, 3].map((i) => <path key={i} d={`M${262 + i * 30} 340 Q${264 + i * 30 + Math.sin(f / 15 + i) * 6} 640 ${258 + i * 32 + Math.sin(f / 12 + i) * 10} 920`} stroke={HL} strokeWidth="4" fill="none" opacity="0.6" />)}
            <Tetes f={f} xs={[275, 370]} y0={900} h={500} />
          </g>
        </g>
      </g>
    </svg>
  );
};
export default Kuntilanak;
