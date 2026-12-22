import React from 'react';
import type {AssetProps} from '../../engine/types';

// Kuntilanak Van Der Wijck (BERGERAK). Gaun putih kusam berdebu bata, rambut hitam panjang, wajah pucat, mata merah, kuku hitam panjang (garis terang).
// berdiri (640x1500): berdiri diam di ruang gelap, lalu maju pelan selangkah, kepala menyentak miring, bahu bergetar tertawa lirih.
// wajah (1080x1920): wajah mendekat dari kegelapan, mata makin menyala, tangan kiri mencengkeram kusen kayu (x≈80–220) dan jari mengetat.
const INK = '#060404', GAUN = '#dcd8d2', GAUN_D = '#a09a90', KULIT = '#d2d2cc', KULIT_D = '#94948c', RAMBUT = '#07080a', HL = '#4a4a50', MERAH = '#ff2a1a';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };

const Kuntilanak: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const w = Math.sin(f / 13);
  if (pose === 'wajah') {
    const s = 0.95 + ease(T) * 0.2; const glow = 0.5 + ease(T * 1.3) * 0.5 + 0.1 * Math.sin(f / 4); const grip = ease(T * 2);
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <g transform={`translate(560 950) scale(${s}) rotate(${-4 * ease(T) + Math.sin(f / 20) * 2}) translate(-540 -950)`}>
          <path d="M240 1920 Q180 900 340 480 Q540 290 740 480 Q890 900 830 1920 Z" fill={RAMBUT} stroke={HL} strokeWidth="8" />
          <path d="M370 580 Q540 440 710 580 Q760 850 670 1070 Q540 1180 410 1070 Q320 850 370 580 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
          <ellipse cx="470" cy="800" rx="72" ry="48" fill="#1a1414" /><ellipse cx="610" cy="800" rx="72" ry="48" fill="#1a1414" />
          <g opacity={glow}>
            <circle cx="470" cy="802" r="62" fill={MERAH} opacity="0.3" /><circle cx="610" cy="802" r="62" fill={MERAH} opacity="0.3" />
            <circle cx="462" cy="804" r="22" fill={MERAH} /><circle cx="602" cy="804" r="22" fill={MERAH} />
            <circle cx="460" cy="806" r="8" fill="#200" /><circle cx="600" cy="806" r="8" fill="#200" />
          </g>
          <path d="M540 850 L522 940 L558 940" stroke={KULIT_D} strokeWidth="8" fill="none" />
          <path d={`M470 1010 Q540 ${990 - Math.abs(Math.sin(f / 4)) * 8} 610 1010 Q585 ${1040 + Math.abs(Math.sin(f / 4)) * 12} 540 1046 Q495 1040 470 1010 Z`} fill="#100606" stroke={INK} strokeWidth="6" />
          {[0, 1, 2, 3].map((i) => <path key={i} d={`M${345 + i * 34} 510 Q${355 + i * 34 + w * 14} 900 ${335 + i * 40 + w * 20} 1500`} stroke={RAMBUT} strokeWidth={26 - i * 2} fill="none" strokeLinecap="round" />)}
        </g>
        {/* tangan mencengkeram kusen kiri */}
        <path d="M420 1920 Q380 1500 300 1240" stroke={KULIT} strokeWidth="70" strokeLinecap="round" fill="none" />
        {[0, 1, 2, 3].map((i) => { const y = 1080 + i * 52; const tip = 150 - grip * 18; return <g key={i}>
          <path d={`M300 ${y + 120} Q240 ${y + 40} ${220} ${y}`} stroke={KULIT} strokeWidth="26" strokeLinecap="round" fill="none" />
          <circle cx="248" cy={y + 50} r="10" fill={KULIT_D} />
          <path d={`M220 ${y} Q180 ${y - 10} ${tip} ${y + 30 + grip * 10}`} stroke="#d0d4dc" strokeWidth="20" strokeLinecap="round" fill="none" />
          <path d={`M220 ${y} Q180 ${y - 10} ${tip} ${y + 30 + grip * 10}`} stroke="#060404" strokeWidth="11" strokeLinecap="round" fill="none" />
        </g>; })}
      </svg>
    );
  }
  const step = ease((T - 0.45) / 0.4); const s = 1 + step * 0.1;
  const laugh = Math.sin(f * 1.2) * Math.max(0, Math.sin(f / 15)) * 5; const jerk = Math.floor(f / 45) % 2 ? -12 : 4;
  return (
    <svg width={640} height={1500} viewBox="0 0 640 1500">
      <g transform={`translate(320 1500) scale(${s}) translate(-320 -1500)`}>
        <path d={`M210 340 Q${180 + w * 8} 700 ${205 + w * 10} 980 L440 980 Q${462 + w * 10} 700 430 340 Z`} fill={RAMBUT} stroke={HL} strokeWidth="6" />
        <path d={`M240 500 Q210 900 170 1490 L${210 + Math.sin(f / 7) * 6} 1470 L260 1494 L310 1470 L360 1494 L410 1470 L470 1490 Q430 900 400 500 Z`} fill={GAUN} stroke={INK} strokeWidth="8" />
        <path d="M320 520 Q310 1000 300 1480" stroke={GAUN_D} strokeWidth="10" fill="none" />
        {[0, 1].map((i) => <ellipse key={i} cx={240 + i * 150} cy={1380} rx="50" ry="26" fill="#7a3a2c" opacity="0.4" />)}
        <g transform={`translate(0 ${laugh})`}>
          <path d="M240 520 Q190 720 200 900 M400 520 Q450 720 440 900" stroke={GAUN} strokeWidth="46" fill="none" strokeLinecap="round" />
          <path d="M240 520 Q190 720 200 900 M400 520 Q450 720 440 900" stroke={INK} strokeWidth="5" fill="none" />
          {[200, 440].map((x) => <g key={x}><ellipse cx={x} cy="920" rx="20" ry="30" fill={KULIT} stroke={INK} strokeWidth="4" />{[-10, 0, 10].map((d) => <g key={d}><path d={`M${x + d} 945 L${x + d * 1.4} 1040`} stroke="#c8ccd4" strokeWidth="10" strokeLinecap="round" /><path d={`M${x + d} 945 L${x + d * 1.4} 1040`} stroke="#000" strokeWidth="5" strokeLinecap="round" /></g>)}</g>)}
          <g transform={`rotate(${jerk} 320 480)`}>
            <ellipse cx="320" cy="400" rx="78" ry="96" fill={KULIT} stroke={INK} strokeWidth="7" />
            <g opacity={0.7 + 0.3 * Math.sin(f / 5)}>
              <circle cx="295" cy="410" r="20" fill={MERAH} opacity="0.35" /><circle cx="348" cy="410" r="20" fill={MERAH} opacity="0.35" />
              <circle cx="295" cy="410" r="8" fill={MERAH} /><circle cx="348" cy="410" r="8" fill={MERAH} />
            </g>
            <path d="M240 330 Q320 280 400 330 Q390 350 380 550 L360 550 Q360 430 340 360 Q305 380 280 550 L240 550 Q230 410 240 330 Z" fill={RAMBUT} stroke={HL} strokeWidth="5" />
            {[0, 1, 2].map((i) => <path key={i} d={`M${255 + i * 18} 350 Q${260 + i * 18 + w * 12} 600 ${250 + i * 20 + w * 18} 860`} stroke={RAMBUT} strokeWidth="18" fill="none" strokeLinecap="round" />)}
          </g>
        </g>
      </g>
    </svg>
  );
};
export default Kuntilanak;
