import React from 'react';
import type {AssetProps} from '../../engine/types';

// Kuntilanak Benteng Pendem (BERGERAK). Gaun putih kusam bernoda lumut, rambut hitam panjang, wajah pucat kehijauan, mata merah, kuku hitam.
// berdiri (640x1500): bahu terguncang tertawa lirih, kepala menyentak miring, rambut bergoyang, lalu maju selangkah. diam = beku (sampul).
// wajah (1080x1920): wajah mendekat di antara dua jeruji (x150 & x930), kedua tangan mencengkeram jeruji, jari mengetat, mata makin menyala.
const INK = '#040505', GAUN = '#d8dcd4', GAUN_D = '#9aa49a', KULIT = '#ccd4c8', KULIT_D = '#8e9a8c', RAMBUT = '#080908', HL = '#4a524a', MERAH = '#ff2a1a';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };

const Kuntilanak: React.FC<AssetProps> = ({frame: f0, durationInFrames: D, pose}) => {
  const diam = pose === 'diam'; const f = diam ? 0 : f0;
  const T = diam ? 0.6 : f / Math.max(1, D); const w = Math.sin(f / 9);
  if (pose === 'wajah') {
    const s = 1 + ease(T) * 0.18; const glow = 0.5 + ease(T * 1.4) * 0.5 + 0.1 * Math.sin(f / 4); const grip = ease(T * 2);
    const Tangan = ({x, dir}: {x: number; dir: number}) => <g>
      <path d={`M${x - dir * 300} 1920 Q${x - dir * 160} 1400 ${x - dir * 40} 1120`} stroke={KULIT} strokeWidth="80" strokeLinecap="round" fill="none" />
      {[0, 1, 2, 3].map((i) => <g key={i}>
        <path d={`M${x - dir * 50} ${1000 + i * 50} Q${x + dir * (30 - grip * 10)} ${990 + i * 50} ${x + dir * (40 - grip * 12)} ${1020 + i * 50}`} stroke={KULIT} strokeWidth="30" strokeLinecap="round" fill="none" />
        <path d={`M${x + dir * (40 - grip * 12)} ${1020 + i * 50} l${-dir * 10} ${40 + grip * 20}`} stroke="#060404" strokeWidth="16" strokeLinecap="round" />
      </g>)}
    </g>;
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <g transform={`translate(540 950) scale(${s}) rotate(${Math.sin(f / 20) * 3}) translate(-540 -950)`}>
          <path d="M220 1920 Q160 900 320 480 Q540 270 760 480 Q920 900 860 1920 Z" fill={RAMBUT} stroke={HL} strokeWidth="8" />
          <path d="M370 570 Q540 430 710 570 Q760 840 670 1060 Q540 1170 410 1060 Q320 840 370 570 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
          <ellipse cx="470" cy="790" rx="72" ry="48" fill="#1a201a" /><ellipse cx="610" cy="790" rx="72" ry="48" fill="#1a201a" />
          <g opacity={glow}>
            <circle cx="470" cy="792" r="62" fill={MERAH} opacity="0.3" /><circle cx="610" cy="792" r="62" fill={MERAH} opacity="0.3" />
            <circle cx="470" cy="792" r="22" fill={MERAH} /><circle cx="610" cy="792" r="22" fill={MERAH} />
            <circle cx="470" cy="792" r="8" fill="#200" /><circle cx="610" cy="792" r="8" fill="#200" />
          </g>
          <path d="M540 840 L522 930 L558 930" stroke={KULIT_D} strokeWidth="8" fill="none" />
          <path d={`M455 990 Q540 ${960 - Math.abs(Math.sin(f / 4)) * 10} 625 990 Q595 ${1040 + Math.abs(Math.sin(f / 4)) * 14} 540 1046 Q485 1040 455 990 Z`} fill="#100606" stroke={INK} strokeWidth="6" />
          {[0, 1, 2, 3].map((i) => <path key={i} d={`M${340 + i * 36} 500 Q${360 + i * 36 + w * 14} 900 ${340 + i * 42 + w * 20} 1500`} stroke={RAMBUT} strokeWidth={26 - i * 2} fill="none" strokeLinecap="round" />)}
        </g>
        <Tangan x={150} dir={1} /><Tangan x={930} dir={-1} />
      </svg>
    );
  }
  const laugh = diam ? 0 : Math.sin(f * 1.1) * (0.5 + 0.5 * Math.sin(f / 13)) * 7;
  const jerk = diam ? -10 : (Math.floor(f / 40) % 2 ? -14 : 6) + Math.sin(f / 7) * 2;
  const s = 1 + ease((T - 0.5) / 0.4) * 0.1;
  const hem = (i: number) => Math.sin(f / 6 + i) * 8;
  return (
    <svg width={640} height={1500} viewBox="0 0 640 1500">
      <g transform={`translate(320 1500) scale(${s}) translate(-320 -1500)`}>
        <path d={`M210 340 Q${170 + w * 10} 700 ${200 + w * 14} 960 L440 960 Q${470 + w * 14} 700 430 340 Z`} fill={RAMBUT} stroke={HL} strokeWidth="6" />
        <path d={`M240 500 Q210 900 160 1490 L${200 + hem(1)} 1468 L240 1494 L${290 + hem(2)} 1466 L340 1495 L${390 + hem(3)} 1466 L440 1493 L${482 + hem(4)} 1470 Q430 900 400 500 Z`} fill={GAUN} stroke={INK} strokeWidth="8" />
        <path d="M320 520 Q310 1000 290 1470" stroke={GAUN_D} strokeWidth="10" fill="none" />
        {[0, 1, 2].map((i) => <ellipse key={i} cx={210 + i * 110} cy={1380 - (i % 2) * 50} rx="44" ry="24" fill="#4a6a3a" opacity="0.55" />)}
        <g transform={`translate(0 ${laugh})`}>
          <path d="M240 520 Q190 720 200 900" stroke={GAUN} strokeWidth="46" fill="none" strokeLinecap="round" />
          <path d="M400 520 Q450 720 440 900" stroke={GAUN} strokeWidth="46" fill="none" strokeLinecap="round" />
          <path d="M240 520 Q190 720 200 900 M400 520 Q450 720 440 900" stroke={INK} strokeWidth="5" fill="none" />
          {[200, 440].map((x) => <g key={x}><ellipse cx={x} cy="920" rx="20" ry="30" fill={KULIT} stroke={INK} strokeWidth="4" />{[-10, 0, 10].map((d) => <path key={d} d={`M${x + d} 945 L${x + d * 1.4} 1030`} stroke="#000" strokeWidth="6" strokeLinecap="round" />)}</g>)}
          <g transform={`rotate(${jerk} 320 480)`}>
            <ellipse cx="320" cy="390" rx="78" ry="96" fill={KULIT} stroke={INK} strokeWidth="7" />
            <g opacity={0.75 + 0.25 * Math.sin(f / 5)}>
              <circle cx="295" cy="400" r="20" fill={MERAH} opacity="0.35" /><circle cx="348" cy="400" r="20" fill={MERAH} opacity="0.35" />
              <circle cx="295" cy="400" r="8" fill={MERAH} /><circle cx="348" cy="400" r="8" fill={MERAH} />
            </g>
            <path d={`M300 450 Q322 ${462 + Math.abs(laugh)} 345 450`} stroke="#200" strokeWidth="6" fill="none" />
            <path d="M240 320 Q320 270 400 320 Q390 340 380 540 L360 540 Q360 420 340 350 Q305 370 280 540 L240 540 Q230 400 240 320 Z" fill={RAMBUT} stroke={HL} strokeWidth="5" />
            {[0, 1, 2].map((i) => <path key={i} d={`M${255 + i * 18} 340 Q${260 + i * 18 + w * 18} 600 ${250 + i * 20 + w * 26} 840`} stroke={RAMBUT} strokeWidth="18" fill="none" strokeLinecap="round" />)}
          </g>
        </g>
      </g>
    </svg>
  );
};
export default Kuntilanak;
