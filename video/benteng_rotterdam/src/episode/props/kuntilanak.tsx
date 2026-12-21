import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#060505';
const GAUN = '#d4cec0', GAUN_D = '#9a9282', KULIT = '#cdc6b6', RAMBUT = '#040303', HL = '#9a8a78';

// Kuntilanak di sel batu: gaun putih panjang kusam bernoda karat dan lumut, rambut hitam lurus sangat panjang sampai betis,
// kulit pucat keabuan, kuku hitam panjang. pose: belakang (default: dilihat dari belakang, menghadap dinding, kepala sedikit
// menunduk, tangan menempel di dinding) | kuku (ECU tangan pucat berkuku hitam panjang menggores dinding)
const Kuntilanak: React.FC<AssetProps> = ({frame: f, pose}) => {
  const sw = Math.sin(f / 30) * 4;
  if (pose === 'kuku') {
    const scr = Math.min(1, (f % 90) / 60);
    return (
      <svg width={1080} height={1100} viewBox="0 0 1080 1100">
        {/* goresan di batu */}
        {[0, 1, 2, 3].map((i) => <path key={i} d={`M${330 + i * 70} ${170 + i * 10} l${-10} ${140 * scr + 40}`} stroke="#e8dcc0" strokeWidth="6" opacity="0.7" strokeLinecap="round" />)}
        {/* lengan dari bawah kanan */}
        <path d="M1120 1100 Q820 900 700 700" stroke={GAUN} strokeWidth="170" fill="none" strokeLinecap="round" />
        <path d="M700 720 Q620 620 580 560" stroke={KULIT} strokeWidth="110" fill="none" strokeLinecap="round" />
        {/* telapak + jari menempel ke dinding (ke atas kiri) */}
        <path d="M480 600 Q460 460 560 440 Q660 460 660 580 Q620 660 520 660 Z" fill={KULIT} stroke={INK} strokeWidth="9" />
        {[0, 1, 2, 3].map((i) => {
          const x = 470 + i * 58, y = 470 - (i === 1 || i === 2 ? 20 : 0);
          return <g key={i}>
            <path d={`M${x + 20} ${y + 20} Q${x} ${y - 100} ${x - 30} ${y - 190}`} stroke={KULIT} strokeWidth="38" fill="none" strokeLinecap="round" />
            <path d={`M${x + 20} ${y + 20} Q${x} ${y - 100} ${x - 30} ${y - 190}`} stroke={INK} strokeWidth="46" fill="none" strokeLinecap="round" opacity="0.15" />
            <path d={`M${x - 30} ${y - 190} Q${x - 46} ${y - 260} ${x - 50} ${y - 330 + 20 * scr}`} stroke="#050505" strokeWidth="15" fill="none" strokeLinecap="round" />
          </g>;
        })}
        <path d="M640 560 Q720 500 740 420" stroke={KULIT} strokeWidth="40" fill="none" strokeLinecap="round" />
        <path d="M740 420 q10 -60 0 -110" stroke="#050505" strokeWidth="14" strokeLinecap="round" />
        {/* helai rambut menjuntai dari atas */}
        {[760, 820, 880, 940].map((x, i) => <path key={x} d={`M${x} -20 Q${x - 20 + sw} 300 ${x + (i % 2 ? 20 : -10)} 700`} stroke={RAMBUT} strokeWidth="16" fill="none" />)}
      </svg>
    );
  }
  // tampak belakang
  return (
    <svg width={480} height={1260} viewBox="0 0 480 1260">
      <ellipse cx="240" cy="1245" rx="150" ry="12" fill="#000" opacity="0.5" />
      <path d="M150 330 Q100 720 72 1245 Q120 1230 160 1248 Q200 1230 240 1250 Q290 1230 330 1248 Q370 1232 408 1245 Q380 720 330 330 Q240 300 150 330 Z" fill={GAUN} stroke={INK} strokeWidth="9" />
      <path d="M190 400 Q170 800 160 1240 M290 400 Q310 800 320 1240" stroke={GAUN_D} strokeWidth="12" fill="none" />
      {[[210, 700, '#6a4a2a'], [300, 980, '#5a5a2a'], [170, 1100, '#6a4a2a']].map(([x, y, c], i) => <ellipse key={i} cx={x as number} cy={y as number} rx="36" ry="18" fill={c as string} opacity="0.5" />)}
      {/* lengan terangkat menempel ke dinding */}
      <path d="M160 360 Q90 280 70 160" stroke={GAUN} strokeWidth="42" fill="none" strokeLinecap="round" />
      <path d="M320 360 Q390 280 410 160" stroke={GAUN} strokeWidth="42" fill="none" strokeLinecap="round" />
      <path d="M58 160 l-6 -70 M70 156 l0 -78 M82 160 l6 -70 M398 160 l-6 -70 M410 156 l0 -78 M422 160 l6 -70" stroke="#050505" strokeWidth="8" strokeLinecap="round" />
      {/* kepala dari belakang, menunduk: hanya rambut */}
      <g transform={`translate(${sw} 0)`}>
        <ellipse cx="240" cy="230" rx="84" ry="100" fill={RAMBUT} stroke={HL} strokeWidth="5" />
        <path d="M160 230 Q140 700 170 1060 L310 1060 Q340 700 320 230 Z" fill={RAMBUT} stroke={HL} strokeWidth="5" />
        {[190, 220, 250, 280].map((x, i) => <path key={x} d={`M${x} 200 Q${x + (i - 1.5) * 6} 600 ${x + (i % 2 ? 8 : -8)} 1050`} stroke={HL} strokeWidth="4" fill="none" opacity="0.8" />)}
      </g>
    </svg>
  );
};
export default Kuntilanak;
