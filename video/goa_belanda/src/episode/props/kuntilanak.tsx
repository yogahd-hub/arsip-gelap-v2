import React from 'react';
import type {AssetProps} from '../../engine/types';

// Kuntilanak Goa Belanda (desain baru): gaun putih panjang BASAH berlengan menggembung di bahu, bercak lumut abu di ujung; rambut hitam basah menggumpal
// jadi helai-helai tebal seperti tali, menutup sisi kanan wajah; kepala sedikit tertunduk, mata menatap dari bawah alis; kulit pucat keabuan.
// berdiri (640x1500): kaku di ambang sel, kepala perlahan terangkat lalu menyentak miring, tetes air dari rambut & gaun, jari berkedut, mendekat pelan.
// wajah (1080x1920): wajah naik dari bawah bingkai, mata melirik ke atas lalu lurus, menyala berdenyut, gumpalan rambut menetes, kuku menggaruk pipi sendiri.
const INK = '#050505', GAUN = '#d4d6d2', GAUN_D = '#9ea29e', NODA = '#5e6a54', KULIT = '#c8ccc8', KULIT_D = '#8a8e8a', RAMBUT = '#050505', HL = '#3e4440', MERAH = '#ff2a1a', AIR = '#cfe0ec';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const Kuku = ({x1, y1, x2, y2}: {x1: number; y1: number; x2: number; y2: number}) => <g><path d={`M${x1} ${y1} L${x2} ${y2}`} stroke="#d8dcd8" strokeWidth="13" strokeLinecap="round" /><path d={`M${x1} ${y1} L${x2} ${y2}`} stroke="#040404" strokeWidth="7" strokeLinecap="round" /></g>;
const Tetes: React.FC<{f: number; xs: number[]; y0: number; h: number}> = ({f, xs, y0, h}) => <g>{xs.map((x, i) => { const p = ((f / 16) + i * 0.37) % 1; return <ellipse key={i} cx={x} cy={y0 + p * h} rx="4" ry="9" fill={AIR} opacity={0.75 * (1 - p)} />; })}</g>;

const Kuntilanak: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D);
  if (pose === 'wajah') {
    const rise = ease(T * 1.6); const s = 0.95 + ease(T) * 0.2; const glow = 0.45 + ease(T * 1.2) * 0.55 + 0.1 * Math.sin(f / 4); const look = ease((T - 0.35) / 0.3);
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <g transform={`translate(540 ${1000 + (1 - rise) * 380}) scale(${s}) rotate(${-4 + Math.sin(f / 20) * 2}) translate(-540 -1000)`}>
          <path d="M200 1960 Q150 900 320 480 Q540 300 760 480 Q930 900 880 1960 Z" fill={RAMBUT} stroke={HL} strokeWidth="8" />
          <path d="M360 580 Q540 450 720 580 Q770 860 680 1090 Q540 1190 400 1090 Q310 860 360 580 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
          <path d="M360 700 Q540 650 720 700" stroke={KULIT_D} strokeWidth="10" fill="none" />
          <ellipse cx="460" cy="820" rx="62" ry="40" fill="#121212" />
          <g opacity={glow}><circle cx="460" cy="822" r="60" fill={MERAH} opacity="0.3" /><circle cx="460" cy={810 + look * 12} r="20" fill={MERAH} /><circle cx="460" cy={812 + look * 12} r="8" fill="#200" /></g>
          <path d="M520 880 L506 960 L540 960" stroke={KULIT_D} strokeWidth="8" fill="none" />
          <path d="M470 1040 Q520 1020 570 1040" stroke="#200606" strokeWidth="10" fill="none" />
          {[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M${560 + i * 34} 480 Q${580 + i * 30 + Math.sin(f / 16 + i) * 8} 900 ${560 + i * 40} 1500`} stroke={RAMBUT} strokeWidth={46 - i * 4} strokeLinecap="round" fill="none" />)}
          {[0, 1].map((i) => <path key={'l' + i} d={`M${400 - i * 40} 500 Q${370 - i * 40} 900 ${380 - i * 40} 1500`} stroke={RAMBUT} strokeWidth="40" strokeLinecap="round" fill="none" />)}
          <Tetes f={f} xs={[580, 640, 700, 390]} y0={1100} h={600} />
        </g>
        <g transform={`translate(0 ${(1 - ease((T - 0.2) / 0.5)) * 600})`}>
          <path d="M60 1960 Q100 1500 200 1300 L330 1320 Q340 1600 300 1960 Z" fill={GAUN} stroke={INK} strokeWidth="8" />
          <path d="M200 1300 Q180 1220 240 1200 L340 1220 Q350 1280 330 1320 Z" fill={KULIT} stroke={INK} strokeWidth="7" />
          {[0, 1, 2, 3].map((i) => { const bx = 240 + i * 26, by = 1210, tx = 290 + i * 46, ty = 1080 + Math.abs(i - 1.5) * 30 + Math.sin(f / 4 + i) * 10; return <g key={i}>
            <path d={`M${bx} ${by} L${tx} ${ty}`} stroke={INK} strokeWidth="28" strokeLinecap="round" /><path d={`M${bx} ${by} L${tx} ${ty}`} stroke={KULIT} strokeWidth="20" strokeLinecap="round" />
            <Kuku x1={tx} y1={ty} x2={tx + 40} y2={ty - 120} />
          </g>; })}
        </g>
      </svg>
    );
  }
  const lift = ease(T / 0.5); const jerk = T > 0.55 ? (Math.floor(f / 30) % 2 ? 10 : -6) : 0; const s = 1 + ease((T - 0.3) / 0.6) * 0.12; const tw = Math.sin(f / 3);
  return (
    <svg width={640} height={1500} viewBox="0 0 640 1500">
      <g transform={`translate(320 1500) scale(${s}) translate(-320 -1500)`}>
        <ellipse cx="320" cy="1490" rx="150" ry="14" fill="#000" opacity="0.3" />
        <path d="M232 480 Q206 900 180 1470 L230 1452 L280 1478 L330 1452 L380 1478 L430 1452 L462 1470 Q436 900 408 480 Z" fill={GAUN} stroke={INK} strokeWidth="8" />
        <path d="M186 1380 Q320 1404 456 1380 L462 1470 L430 1452 L380 1478 L330 1452 L280 1478 L230 1452 L180 1470 Z" fill={NODA} opacity="0.6" />
        {[260, 300, 340, 380].map((x, i) => <path key={x} d={`M${x} 540 Q${x - 8 + (i % 2) * 10} 1000 ${x - 14} 1440`} stroke={GAUN_D} strokeWidth="9" fill="none" />)}
        <Tetes f={f} xs={[210, 280, 360, 440]} y0={1470} h={30} />
        {[-1, 1].map((sd) => { const sx = 320 + sd * 86; return <g key={sd}>
          <ellipse cx={sx} cy="540" rx="44" ry="54" fill={GAUN} stroke={INK} strokeWidth="6" />
          <path d={`M${sx} 580 Q${sx + sd * 20} 780 ${sx + sd * 14} 980`} stroke={GAUN} strokeWidth="38" strokeLinecap="round" fill="none" /><path d={`M${sx} 580 Q${sx + sd * 20} 780 ${sx + sd * 14} 980`} stroke={INK} strokeWidth="4" fill="none" />
          <ellipse cx={sx + sd * 14} cy="1000" rx="18" ry="26" fill={KULIT} stroke={INK} strokeWidth="5" />
          {[-10, -3, 4, 11].map((d, j) => <g key={j}><path d={`M${sx + sd * 14 + d} 1022 L${sx + sd * 14 + d * 1.3} ${1080 + (j === 1 ? tw * 6 : 0)}`} stroke={KULIT} strokeWidth="8" strokeLinecap="round" /><Kuku x1={sx + sd * 14 + d * 1.3} y1={1080 + (j === 1 ? tw * 6 : 0)} x2={sx + sd * 14 + d * 1.5} y2={1140} /></g>)}
        </g>; })}
        <g transform={`rotate(${jerk + (1 - lift) * 14} 320 470)`}>
          <ellipse cx="320" cy="400" rx="74" ry="92" fill={KULIT} stroke={INK} strokeWidth="7" />
          <g opacity={0.6 + 0.4 * Math.sin(f / 5)}><circle cx="296" cy={392 + (1 - lift) * 10} r="18" fill={MERAH} opacity="0.35" /><circle cx="296" cy={392 + (1 - lift) * 10} r="7" fill={MERAH} /></g>
          <path d="M246 360 Q300 340 340 360" stroke="#1a1a1a" strokeWidth="6" fill="none" />
          {[0, 1, 2, 3].map((i) => <path key={i} d={`M${320 + i * 22} 320 Q${336 + i * 22} 600 ${326 + i * 24 + Math.sin(f / 15 + i) * 6} 900`} stroke={RAMBUT} strokeWidth={30 - i * 3} strokeLinecap="round" fill="none" />)}
          {[0, 1].map((i) => <path key={'l' + i} d={`M${262 - i * 20} 330 Q${246 - i * 20} 600 ${250 - i * 22} 880`} stroke={RAMBUT} strokeWidth="28" strokeLinecap="round" fill="none" />)}
          <path d="M240 330 Q320 270 400 330 Q360 310 320 312 Q280 310 240 330 Z" fill={RAMBUT} />
          <Tetes f={f} xs={[340, 384, 240]} y0={900} h={500} />
        </g>
      </g>
    </svg>
  );
};
export default Kuntilanak;
