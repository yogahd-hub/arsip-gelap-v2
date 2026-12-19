import React from 'react';
import type {AssetProps} from '../../engine/types';

// Kuntilanak: gaun putih panjang kusam & robek di ujung, rambut hitam sangat panjang kusut menutupi
// sebagian wajah, wajah pucat kehijauan, rongga mata hitam dengan pupil merah menyala, seringai tipis,
// lengan kurus abu dengan kuku hitam panjang. Aura hijau pucat.
// pose: bertengger (duduk di dahan, rambut menjuntai; bawah SVG = ujung rambut) | wajah (close-up) | melayang (default)
const INK = '#0c0a0d';
const GOWN = '#d8d4c2', GOWN_SH = '#a9a693', SKIN = '#b7c4a3', SKIN_SH = '#8d9c7c', HAIR = '#060508';

const Eye: React.FC<{cx: number; cy: number; s: number; glow: number; blink: boolean; tilt: number}> = ({cx, cy, s, glow, blink, tilt}) => (
  <g transform={`rotate(${tilt} ${cx} ${cy})`}>
    <ellipse cx={cx} cy={cy} rx={44 * s} ry={34 * s} fill="#1c1016" />
    <ellipse cx={cx} cy={cy + 2 * s} rx={30 * s} ry={blink ? 2 : 20 * s} fill="#05030a" />
    {!blink && (
      <g>
        <circle cx={cx} cy={cy + 2 * s} r={16 * s} fill="#ff2416" opacity={0.25 * glow} />
        <circle cx={cx} cy={cy + 2 * s} r={6.5 * s} fill="#ff3a22" opacity={glow} />
        <circle cx={cx - 2 * s} cy={cy} r={2 * s} fill="#ffd0c0" opacity={glow} />
      </g>
    )}
  </g>
);

const Face: React.FC<{frame: number; s?: number}> = ({frame, s = 1}) => {
  const t = frame / 30;
  const glow = 0.75 + 0.25 * Math.sin(t * 5);
  const blink = frame % 120 > 116;
  return (
    <g>
      {/* wajah lonjong pucat */}
      <path d={`M${-120 * s} ${-40 * s} Q${-125 * s} ${-190 * s} 0 ${-200 * s} Q${125 * s} ${-190 * s} ${120 * s} ${-40 * s}
        Q${110 * s} ${120 * s} 0 ${170 * s} Q${-110 * s} ${120 * s} ${-120 * s} ${-40 * s} Z`} fill={SKIN} stroke={INK} strokeWidth={8 * s} />
      {/* cekungan pipi & bawah mata */}
      <path d={`M${-95 * s} ${10 * s} Q${-70 * s} ${70 * s} ${-40 * s} ${100 * s}`} stroke={SKIN_SH} strokeWidth={14 * s} fill="none" strokeLinecap="round" />
      <path d={`M${95 * s} ${10 * s} Q${70 * s} ${70 * s} ${40 * s} ${100 * s}`} stroke={SKIN_SH} strokeWidth={14 * s} fill="none" strokeLinecap="round" />
      <Eye cx={-50 * s} cy={-40 * s} s={s} glow={glow} blink={blink} tilt={10} />
      <Eye cx={50 * s} cy={-40 * s} s={s} glow={glow} blink={blink} tilt={-10} />
      {/* alis menurun */}
      <path d={`M${-95 * s} ${-95 * s} L${-20 * s} ${-75 * s} M${95 * s} ${-95 * s} L${20 * s} ${-75 * s}`} stroke="#3c3a33" strokeWidth={8 * s} strokeLinecap="round" />
      {/* hidung tipis */}
      <path d={`M${-6 * s} ${0} Q${-14 * s} ${40 * s} ${4 * s} ${48 * s}`} stroke={SKIN_SH} strokeWidth={6 * s} fill="none" strokeLinecap="round" />
      {/* seringai lebar tipis */}
      <path d={`M${-62 * s} ${86 * s} Q0 ${118 * s} ${62 * s} ${86 * s} Q0 ${134 * s} ${-62 * s} ${86 * s} Z`} fill="#2a0a0c" stroke={INK} strokeWidth={6 * s} />
      {[-40, -20, 0, 20, 40].map((x, i) => (
        <path key={i} d={`M${x * s} ${98 * s} l${4 * s} ${12 * s}`} stroke="#d8cfb4" strokeWidth={4 * s} strokeLinecap="round" />
      ))}
      <path d={`M${-62 * s} ${86 * s} l${-10 * s} ${-6 * s} M${62 * s} ${86 * s} l${10 * s} ${-6 * s}`} stroke="#6a1a1a" strokeWidth={5 * s} strokeLinecap="round" />
    </g>
  );
};

// helai rambut menjuntai, bergoyang dihitung dari frame
const Strands: React.FC<{x0: number; x1: number; y0: number; len: number; n: number; frame: number; w?: number}> = ({x0, x1, y0, len, n, frame, w = 18}) => {
  const t = frame / 30;
  return (
    <g>
      {Array.from({length: n}, (_, i) => {
        const k = i / (n - 1);
        const x = x0 + (x1 - x0) * k;
        const sw = Math.sin(t * 1.3 + i * 0.9) * 22;
        const l = len * (0.82 + 0.18 * Math.sin(i * 2.3));
        return <path key={i} d={`M${x} ${y0} C${x + sw * 0.4} ${y0 + l * 0.35} ${x - sw} ${y0 + l * 0.7} ${x + sw * 0.6} ${y0 + l}`}
          stroke={HAIR} strokeWidth={w} fill="none" strokeLinecap="round" />;
      })}
    </g>
  );
};

const Kunti: React.FC<AssetProps> = ({frame, pose = 'melayang'}) => {
  const t = frame / 30;

  if (pose === 'wajah') {
    // close-up: wajah besar, rambut menutup sisi kiri & sebagian kanan, helai di depan wajah
    return (
      <svg width={1000} height={1300} viewBox="0 0 1000 1300" style={{overflow: 'visible'}}>
        <ellipse cx={500} cy={560} rx={460} ry={560} fill="#7dff9a" opacity={0.08} />
        <path d="M120 1300 Q100 600 220 330 Q330 120 500 110 Q680 120 790 330 Q900 600 880 1300 Z" fill={HAIR} />
        <path d="M250 1300 Q300 1000 330 930 L670 930 Q700 1000 750 1300 Z" fill={GOWN} stroke={INK} strokeWidth="10" />
        <g transform="translate(500 600)"><Face frame={frame} s={2} /></g>
        {/* poni & helai menutup separuh wajah kiri */}
        <path d={`M240 260 Q390 170 480 215 Q${390 + Math.sin(t) * 8} 380 ${345 + Math.sin(t) * 10} 700 Q${320 + Math.sin(t * 1.2) * 12} 900 300 1100 L250 1100 Z`} fill={HAIR} />
        <Strands x0={455} x1={475} y0={230} len={560} n={2} frame={frame} w={9} />
        <Strands x0={230} x1={330} y0={300} len={900} n={5} frame={frame + 20} w={24} />
        <Strands x0={700} x1={800} y0={330} len={900} n={5} frame={frame + 40} w={24} />
      </svg>
    );
  }

  if (pose === 'bertengger') {
    // duduk di dahan (dahan pada y≈520 di SVG), gaun & rambut menjuntai ke bawah. Bawah SVG = ujung rambut.
    const lean = Math.sin(t * 0.7) * 3;
    return (
      <svg width={700} height={1300} viewBox="0 0 700 1300" style={{overflow: 'visible'}}>
        <ellipse cx={350} cy={430} rx={330} ry={420} fill="#7dff9a" opacity={0.07} />
        <g transform={`rotate(${lean} 350 520)`}>
          {/* rambut belakang menjuntai sangat panjang */}
          <path d={`M210 170 Q150 500 ${190 + Math.sin(t) * 15} 1300 L${510 + Math.sin(t * 1.1) * 15} 1300 Q550 500 490 170 Z`} fill={HAIR} />
          <Strands x0={200} x1={500} y0={300} len={1000} n={9} frame={frame} w={20} />
          {/* gaun: badan, pangkuan di dahan, kain menjuntai sobek */}
          <path d="M260 250 Q240 380 230 520 L470 520 Q460 380 440 250 Q350 220 260 250 Z" fill={GOWN} stroke={INK} strokeWidth="9" />
          <path d={`M200 500 Q350 470 500 500 L${530 + Math.sin(t * 1.5) * 10} 860 L480 820 L450 900 L400 840 L350 930 L300 840 L250 900 L220 820 L${170 + Math.sin(t * 1.4) * 10} 860 Z`}
            fill={GOWN} stroke={INK} strokeWidth="9" strokeLinejoin="round" />
          <path d="M260 560 Q270 700 255 840 M350 560 L350 900 M440 560 Q430 700 445 840" stroke={GOWN_SH} strokeWidth="10" fill="none" />
          {/* lengan kurus memegang dahan, kuku hitam panjang */}
          {[[-1, 255], [1, 445]].map(([d, x0], i) => (
            <g key={i}>
              <path d={`M${x0} 290 Q${x0 + d * 70} 400 ${x0 + d * 90} 515`} stroke={INK} strokeWidth="34" fill="none" strokeLinecap="round" />
              <path d={`M${x0} 290 Q${x0 + d * 70} 400 ${x0 + d * 90} 515`} stroke={SKIN} strokeWidth="22" fill="none" strokeLinecap="round" />
              {[0, 1, 2, 3].map((k) => (
                <path key={k} d={`M${x0 + d * (78 + k * 9)} 512 l${d * 4} 46`} stroke={INK} strokeWidth="7" strokeLinecap="round" />
              ))}
            </g>
          ))}
          {/* kepala menunduk sedikit, wajah mengintip dari sela rambut */}
          <g transform="translate(350 175) rotate(8)"><Face frame={frame} s={0.62} /></g>
          <path d="M240 60 Q350 0 460 60 Q470 120 450 170 Q420 110 350 105 Q300 140 270 220 Q230 160 240 60 Z" fill={HAIR} />
        </g>
      </svg>
    );
  }

  if (pose === 'belakang') {
    // dilihat dari belakang, menghadap dinding, kepala sedikit menunduk: rambut menutup seluruh punggung
    const sway = Math.sin(t * 0.9) * 2;
    return (
      <svg width={520} height={1100} viewBox="0 0 520 1100" style={{overflow: 'visible'}}>
        <g transform={`rotate(${sway} 260 1100)`}>
          <path d={`M150 320 Q120 700 ${110 + Math.sin(t * 1.6) * 12} 1090 L180 1060 L240 1100 L300 1060 L360 1100 L${410 + Math.sin(t * 1.5) * 12} 1090 Q400 700 370 320 Q260 290 150 320 Z`} fill={GOWN} stroke={INK} strokeWidth="9" strokeLinejoin="round" />
          <path d="M200 400 Q190 700 185 1000 M320 400 Q330 700 335 1000" stroke={GOWN_SH} strokeWidth="10" fill="none" />
          {/* lengan menjuntai kaku, kuku hitam */}
          {[[-1, 150], [1, 370]].map(([d, x0], i) => (
            <g key={i}>
              <path d={`M${x0} 340 Q${x0 + d * 30} 520 ${x0 + d * 24} 690`} stroke={INK} strokeWidth="32" fill="none" strokeLinecap="round" />
              <path d={`M${x0} 340 Q${x0 + d * 30} 520 ${x0 + d * 24} 690`} stroke={SKIN} strokeWidth="20" fill="none" strokeLinecap="round" />
              {[0, 1, 2, 3].map((k) => <path key={k} d={`M${x0 + d * 24 + (k - 1.5) * 7} 688 l${d * 3} 52`} stroke={INK} strokeWidth="6" strokeLinecap="round" />)}
            </g>
          ))}
          {/* kepala dari belakang + rambut sangat panjang menutup punggung */}
          <ellipse cx="262" cy="200" rx="92" ry="112" fill={HAIR} />
          <path d={`M175 200 Q150 520 ${165 + Math.sin(t) * 10} 860 L${355 + Math.sin(t * 1.1) * 10} 860 Q370 520 349 200 Z`} fill={HAIR} />
          <Strands x0={180} x1={345} y0={240} len={660} n={8} frame={frame} w={16} />
        </g>
      </svg>
    );
  }

  // melayang: berdiri melayang, gaun menutup kaki, ujung gaun berasap
  const bob = Math.sin(t * 1.6) * 12;
  return (
    <svg width={520} height={1100} viewBox="0 0 520 1100" style={{overflow: 'visible'}}>
      <g transform={`translate(0 ${bob - 40})`}>
        <path d={`M190 140 Q130 500 ${160 + Math.sin(t) * 12} 900 L${360 + Math.sin(t) * 12} 900 Q390 500 330 140 Z`} fill={HAIR} />
        <path d={`M180 300 Q160 600 ${120 + Math.sin(t * 2) * 15} 1040 L200 1000 L260 1060 L320 1000 L${400 + Math.sin(t * 2.2) * 15} 1040 Q360 600 340 300 Q260 270 180 300 Z`} fill={GOWN} stroke={INK} strokeWidth="9" strokeLinejoin="round" />
        <g transform="translate(260 200)"><Face frame={frame} s={0.6} /></g>
        <path d="M150 80 Q260 10 370 80 Q380 150 360 200 Q330 130 260 125 Q210 160 180 240 Q140 170 150 80 Z" fill={HAIR} />
        <Strands x0={170} x1={350} y0={150} len={600} n={7} frame={frame} w={16} />
      </g>
    </svg>
  );
};
export default Kunti;
