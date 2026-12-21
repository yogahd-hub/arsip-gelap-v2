import React from 'react';
import type {AssetProps} from '../../engine/types';

// Kuntilanak Sasaksaat (BERGERAK): gaun putih kusam basah, rambut hitam panjang tertiup angin terowongan, wajah pucat kebiruan,
// mata merah menyala, kuku hitam panjang. Tanpa latar sendiri.
// pose berdiri (640x1500): perlahan mendekat, kepala miring pelan, rambut & ujung gaun berkibar, jari berkedut.
// pose wajah (1080x1920): wajah mendekat, mata makin menyala, tangan menggores batu ke bawah meninggalkan goresan.
const INK = '#04060a', GAUN = '#d6dae0', GAUN_D = '#98a0ac', KULIT = '#c8d2dc', KULIT_D = '#8e9aa8', RAMBUT = '#08080a', HL = '#4a5262', MERAH = '#ff2a1a';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };

const Kuntilanak: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D);
  const w = Math.sin(f / 9);
  if (pose === 'wajah') {
    const s = 1 + ease(T) * 0.15; const glow = 0.5 + ease(T * 1.5) * 0.5 + 0.1 * Math.sin(f / 4);
    const drag = ease((T - 0.15) / 0.7) * 260;
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        {/* goresan kuku di batu basah */}
        {[0, 1, 2, 3].map((i) => <path key={'g' + i} d={`M${150 + i * 62} 980 v${drag}`} stroke="#c8d8ec" strokeWidth="6" opacity="0.5" />)}
        <g transform={`translate(540 1000) scale(${s}) rotate(${-4 * ease(T)}) translate(-540 -1000)`}>
          <path d={`M190 1920 Q130 900 300 460 Q540 250 780 460 Q950 900 890 1920 Z`} fill={RAMBUT} stroke={HL} strokeWidth="8" />
          <path d="M360 560 Q540 420 720 560 Q770 840 680 1060 Q540 1170 400 1060 Q310 840 360 560 Z" fill={KULIT} stroke={INK} strokeWidth="10" />
          <path d="M400 1060 Q540 1170 680 1060 Q630 1110 540 1120 Q450 1110 400 1060 Z" fill={KULIT_D} />
          <ellipse cx="465" cy="790" rx="74" ry="50" fill="#1a2028" /><ellipse cx="615" cy="790" rx="74" ry="50" fill="#1a2028" />
          <g opacity={glow}>
            <circle cx="465" cy="792" r="64" fill={MERAH} opacity="0.3" /><circle cx="615" cy="792" r="64" fill={MERAH} opacity="0.3" />
            <circle cx="465" cy="792" r="22" fill={MERAH} /><circle cx="615" cy="792" r="22" fill={MERAH} />
            <circle cx="465" cy="792" r="8" fill="#200" /><circle cx="615" cy="792" r="8" fill="#200" />
          </g>
          <path d="M540 840 L522 930 L558 930" stroke={KULIT_D} strokeWidth="8" fill="none" />
          <path d="M460 1000 Q540 975 620 1000 Q590 1040 540 1045 Q490 1040 460 1000 Z" fill="#100606" stroke={INK} strokeWidth="6" />
          {[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M${330 + i * 36} 480 Q${350 + i * 36 + w * 14} 900 ${330 + i * 42 + w * 20} 1500`} stroke={RAMBUT} strokeWidth={26 - i * 2} fill="none" strokeLinecap="round" />)}
          {[0, 1].map((i) => <path key={'r' + i} d={`M${700 + i * 44} 480 Q${690 + i * 44 + w * 14} 900 ${720 + i * 44 + w * 20} 1500`} stroke={RAMBUT} strokeWidth="24" fill="none" strokeLinecap="round" />)}
        </g>
        {/* tangan menggores batu ke bawah */}
        <g transform={`translate(0 ${drag})`}>
          <path d="M60 1920 Q120 1300 200 1180 L330 1190 Q360 1300 320 1920 Z" fill={KULIT} stroke={INK} strokeWidth="8" />
          {[0, 1, 2, 3].map((i) => <g key={'j' + i}>
            <path d={`M${190 + i * 40} 1200 Q${170 + i * 50} 1110 ${158 + i * 58} 1020`} stroke={KULIT} strokeWidth="20" strokeLinecap="round" fill="none" />
            <path d={`M${158 + i * 58} 1025 Q${150 + i * 60} 960 ${150 + i * 62} 870`} stroke={KULIT_D} strokeWidth="21" strokeLinecap="round" fill="none" />
            <path d={`M${158 + i * 58} 1025 Q${150 + i * 60} 960 ${150 + i * 62} 870`} stroke="#0a0606" strokeWidth="13" strokeLinecap="round" fill="none" />
          </g>)}
        </g>
      </svg>
    );
  }
  const s = 1 + ease(T) * 0.14; const tilt = -16 * ease((T - 0.15) / 0.6);
  const twitch = Math.floor(f / 11) % 7 === 0 ? 4 : 0;
  const hem = (i: number) => Math.sin(f / 6 + i) * 10;
  return (
    <svg width={640} height={1500} viewBox="0 0 640 1500">
      <g transform={`translate(320 1500) scale(${s}) translate(-320 -1500)`}>
        <path d={`M210 340 Q${170 + w * 10} 700 ${200 + w * 16} 960 L440 960 Q${470 + w * 16} 700 430 340 Z`} fill={RAMBUT} stroke={HL} strokeWidth="6" />
        <path d={`M240 500 Q210 900 160 1490 L${200 + hem(1)} 1468 L240 1494 L${290 + hem(2)} 1466 L340 1495 L${390 + hem(3)} 1466 L440 1493 L${482 + hem(4)} 1470 Q430 900 400 500 Z`} fill={GAUN} stroke={INK} strokeWidth="8" />
        <path d="M320 520 Q310 1000 290 1470" stroke={GAUN_D} strokeWidth="10" fill="none" />
        <path d="M390 560 Q420 1000 440 1470" stroke={GAUN_D} strokeWidth="8" fill="none" />
        {[0, 1, 2].map((i) => <ellipse key={i} cx={210 + i * 110} cy={1400 - (i % 2) * 40} rx="40" ry="22" fill="#4a5a6a" opacity="0.5" />)}
        <g transform={`translate(0 ${twitch})`}>
          <path d="M240 520 Q190 720 200 900" stroke={GAUN} strokeWidth="46" fill="none" strokeLinecap="round" />
          <path d="M240 520 Q190 720 200 900" stroke={INK} strokeWidth="5" fill="none" />
          <ellipse cx="200" cy="920" rx="20" ry="30" fill={KULIT} stroke={INK} strokeWidth="4" />
          {[-10, 0, 10].map((d) => <path key={d} d={`M${200 + d} 945 L${198 + d * 1.4} 1030`} stroke="#000" strokeWidth="6" strokeLinecap="round" />)}
        </g>
        <path d="M400 520 Q450 720 440 900" stroke={GAUN} strokeWidth="46" fill="none" strokeLinecap="round" />
        <path d="M400 520 Q450 720 440 900" stroke={INK} strokeWidth="5" fill="none" />
        <ellipse cx="440" cy="920" rx="20" ry="30" fill={KULIT} stroke={INK} strokeWidth="4" />
        {[-10, 0, 10].map((d) => <path key={'b' + d} d={`M${440 + d} 945 L${442 + d * 1.4} 1030`} stroke="#000" strokeWidth="6" strokeLinecap="round" />)}
        <g transform={`rotate(${tilt} 320 480)`}>
          <ellipse cx="320" cy="390" rx="78" ry="96" fill={KULIT} stroke={INK} strokeWidth="7" />
          <g opacity={0.7 + 0.3 * Math.sin(f / 5)}>
            <circle cx="295" cy="400" r="20" fill={MERAH} opacity="0.35" /><circle cx="348" cy="400" r="20" fill={MERAH} opacity="0.35" />
            <circle cx="295" cy="400" r="8" fill={MERAH} /><circle cx="348" cy="400" r="8" fill={MERAH} />
          </g>
          <path d="M240 320 Q320 270 400 320 Q390 340 380 540 L360 540 Q360 420 340 350 Q305 370 280 540 L240 540 Q230 400 240 320 Z" fill={RAMBUT} stroke={HL} strokeWidth="5" />
          {[0, 1, 2].map((i) => <path key={i} d={`M${255 + i * 18} 340 Q${260 + i * 18 + w * 18} 600 ${250 + i * 20 + w * 30} 840`} stroke={RAMBUT} strokeWidth="18" fill="none" strokeLinecap="round" />)}
        </g>
      </g>
    </svg>
  );
};
export default Kuntilanak;
