import React from 'react';
import type {AssetProps} from '../../engine/types';

// Kuntilanak Cemoro Sewu (BERGERAK). Gaun putih kusam basah, rambut hitam panjang basah berembun (tetes jatuh), wajah pucat kekuningan kena lampu.
// berdiri (640x1500): diam kaku lalu kepala pelan menoleh ke kamera, rambut bergoyang berat, tetes embun jatuh dari ujung rambut.
// wajah (1080x1920): wajah bergeser dari menyamping ke menatap kamera, mata menyala makin terang, tangan kuku hitam panjang terangkat (kuku bergaris terang agar terlihat).
const INK = '#040605', GAUN = '#dcdcd0', GAUN_D = '#a0a090', KULIT = '#d4d2b8', KULIT_D = '#9a9880', RAMBUT = '#07080a', HL = '#4a4e44', MERAH = '#ff2a1a';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };

const Kuntilanak: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const w = Math.sin(f / 12);
  if (pose === 'wajah') {
    const turn = 1 - ease(T / 0.45); const s = 1 + ease(T) * 0.14; const glow = 0.5 + ease(T * 1.3) * 0.5 + 0.1 * Math.sin(f / 4);
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <g transform={`translate(${turn * 160} 0) translate(540 950) scale(${s}) translate(-540 -950)`}>
          <path d="M240 1920 Q180 900 340 480 Q540 290 740 480 Q890 900 830 1920 Z" fill={RAMBUT} stroke={HL} strokeWidth="8" />
          <g transform={`translate(540 0) scale(${1 - turn * 0.35} 1) translate(-540 0)`}>
            <path d="M370 580 Q540 440 710 580 Q760 850 670 1070 Q540 1180 410 1070 Q320 850 370 580 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
            <ellipse cx={470 - turn * 30} cy="800" rx="72" ry="48" fill="#1c1c14" /><ellipse cx={610 - turn * 30} cy="800" rx="72" ry="48" fill="#1c1c14" />
            <g opacity={glow}>
              <circle cx={470 - turn * 30} cy="802" r="62" fill={MERAH} opacity="0.3" /><circle cx={610 - turn * 30} cy="802" r="62" fill={MERAH} opacity="0.3" />
              <circle cx={470 - turn * 50} cy="802" r="22" fill={MERAH} /><circle cx={610 - turn * 50} cy="802" r="22" fill={MERAH} />
              <circle cx={470 - turn * 52} cy="802" r="8" fill="#200" /><circle cx={610 - turn * 52} cy="802" r="8" fill="#200" />
            </g>
            <path d="M540 850 L522 940 L558 940" stroke={KULIT_D} strokeWidth="8" fill="none" />
            <path d="M470 1010 Q540 990 610 1010 Q585 1040 540 1044 Q495 1040 470 1010 Z" fill="#100606" stroke={INK} strokeWidth="6" />
          </g>
          {[0, 1, 2, 3].map((i) => <path key={i} d={`M${345 + i * 34} 510 Q${355 + i * 34 + w * 12} 900 ${335 + i * 40 + w * 18} 1500`} stroke={RAMBUT} strokeWidth={26 - i * 2} fill="none" strokeLinecap="round" />)}
          {Array.from({length: 6}, (_, i) => <circle key={'e' + i} cx={360 + i * 70} cy={((f * (3 + i % 3) + i * 200) % 900) + 900} r="7" fill="#e8f0e0" opacity="0.7" />)}
        </g>
        <g transform={`translate(0 ${(1 - ease((T - 0.3) / 0.4)) * 500})`}>
          <path d="M120 1920 Q140 1500 200 1320 L320 1300 Q340 1500 300 1920 Z" fill={KULIT} stroke={INK} strokeWidth="8" />
          {[0, 1, 2, 3].map((i) => { const bx = 170 + i * 36, by = 1320, tx = 130 + i * 70, ty = 1140 - Math.abs(i - 1.5) * 40, nx = tx + (tx - bx) * 0.5, ny = ty - 160; return <g key={i}>
            <path d={`M${bx} ${by} Q${(bx + tx) / 2} ${(by + ty) / 2} ${tx} ${ty}`} stroke={KULIT} strokeWidth="24" strokeLinecap="round" fill="none" />
            <circle cx={(bx + tx) / 2} cy={(by + ty) / 2} r="12" fill={KULIT_D} />
            <path d={`M${tx} ${ty} Q${tx + (nx - tx) * 0.4} ${ty - 90} ${nx} ${ny}`} stroke="#d8dcc8" strokeWidth="22" strokeLinecap="round" fill="none" />
            <path d={`M${tx} ${ty} Q${tx + (nx - tx) * 0.4} ${ty - 90} ${nx} ${ny}`} stroke="#060404" strokeWidth="13" strokeLinecap="round" fill="none" />
          </g>; })}
        </g>
      </svg>
    );
  }
  const look = 22 * ease((T - 0.35) / 0.4); const hem = (i: number) => Math.sin(f / 8 + i) * 6;
  return (
    <svg width={640} height={1500} viewBox="0 0 640 1500">
      <path d={`M210 340 Q${180 + w * 8} 700 ${205 + w * 10} 980 L440 980 Q${462 + w * 10} 700 430 340 Z`} fill={RAMBUT} stroke={HL} strokeWidth="6" />
      <path d={`M240 500 Q210 900 160 1490 L${200 + hem(1)} 1468 L240 1494 L${290 + hem(2)} 1466 L340 1495 L${390 + hem(3)} 1466 L440 1493 L${482 + hem(4)} 1470 Q430 900 400 500 Z`} fill={GAUN} stroke={INK} strokeWidth="8" />
      <path d="M320 520 Q310 1000 290 1470" stroke={GAUN_D} strokeWidth="10" fill="none" />
      <path d="M240 520 Q190 720 200 900 M400 520 Q450 720 440 900" stroke={GAUN} strokeWidth="46" fill="none" strokeLinecap="round" />
      <path d="M240 520 Q190 720 200 900 M400 520 Q450 720 440 900" stroke={INK} strokeWidth="5" fill="none" />
      {[200, 440].map((x) => <g key={x}><ellipse cx={x} cy="920" rx="20" ry="30" fill={KULIT} stroke={INK} strokeWidth="4" />{[-10, 0, 10].map((d) => <g key={d}><path d={`M${x + d} 945 L${x + d * 1.4} 1040`} stroke="#c8ccb8" strokeWidth="10" strokeLinecap="round" /><path d={`M${x + d} 945 L${x + d * 1.4} 1040`} stroke="#000" strokeWidth="5" strokeLinecap="round" /></g>)}</g>)}
      {Array.from({length: 5}, (_, i) => <circle key={'t' + i} cx={220 + i * 50} cy={980 + ((f * 6 + i * 90) % 480)} r="5" fill="#e8f0e0" opacity="0.7" />)}
      <g transform={`rotate(${look} 320 480)`}>
        <ellipse cx="320" cy="390" rx="78" ry="96" fill={KULIT} stroke={INK} strokeWidth="7" />
        <g opacity={0.3 + ease((T - 0.35) / 0.4) * 0.7}>
          <circle cx="295" cy="400" r="20" fill={MERAH} opacity="0.35" /><circle cx="348" cy="400" r="20" fill={MERAH} opacity="0.35" />
          <circle cx="295" cy="400" r="8" fill={MERAH} /><circle cx="348" cy="400" r="8" fill={MERAH} />
        </g>
        <path d="M240 320 Q320 270 400 320 Q390 340 380 540 L360 540 Q360 420 340 350 Q305 370 280 540 L240 540 Q230 400 240 320 Z" fill={RAMBUT} stroke={HL} strokeWidth="5" />
        {[0, 1, 2].map((i) => <path key={i} d={`M${255 + i * 18} 340 Q${260 + i * 18 + w * 10} 600 ${250 + i * 20 + w * 14} 840`} stroke={RAMBUT} strokeWidth="18" fill="none" strokeLinecap="round" />)}
      </g>
    </svg>
  );
};
export default Kuntilanak;
