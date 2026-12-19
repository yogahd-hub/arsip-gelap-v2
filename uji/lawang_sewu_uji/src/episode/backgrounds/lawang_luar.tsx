import React from 'react';
import type {AssetProps} from '../../engine/types';

// Bangunan kolonial Lawang Sewu (Semarang), malam, sorot biru dingin dari bawah, lumut hijau pucat.
// pose: fasad (WIDE: dua menara kembar berkubah, sayap dengan deret lengkung)
//       lengkung_bawah (DARI BAWAH: deret lengkungan pintu tinggi simetris tak berujung)
//       jendela_bawah (DARI BAWAH: satu jendela lengkung tinggi lantai dua, gelap)
//       jendela_kaca (MEDIUM: bingkai jendela lantai dua, dalam ruangan redup; kaca = prop kaca_jendela)
//       tangga_keluar (MEDIUM: tangga naik menuju pintu lengkung terbuka bercahaya biru malam)
const INK = '#070a0f';
const WALL = '#8a9096', WALL_SH = '#5e666e', WALL_D = '#3c444c', ROOF = '#5a2c24', MOSS = '#6f8f6a', BLUE = '#6fa8dc';

const Arch: React.FC<{x: number; y: number; w: number; h: number; fill?: string; sw?: number}> = ({x, y, w, h, fill = '#05080d', sw = 8}) => (
  <path d={`M${x} ${y + h} V${y + w / 2} A${w / 2} ${w / 2} 0 0 1 ${x + w} ${y + w / 2} V${y + h} Z`} fill={fill} stroke={INK} strokeWidth={sw} />
);

const Night: React.FC<{id: string}> = ({id}) => (
  <>
    <defs><linearGradient id={id} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#03060b" /><stop offset="1" stopColor="#14263a" /></linearGradient></defs>
    <rect width="1080" height="1920" fill={`url(#${id})`} />
  </>
);

const LawangLuar: React.FC<AssetProps> = ({frame, pose = 'fasad'}) => {
  const t = frame / 30;
  const flick = 0.85 + 0.15 * Math.sin(t * 2.3);

  if (pose === 'lengkung_bawah') {
    // perspektif mendongak: lengkungan mengecil ke titik hilang di atas (540, 200)
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <Night id="llb" />
        <rect width="1080" height="1920" fill="#05080d" />
        {[0, 1, 2, 3, 4, 5, 6].map((i) => {
          const k = Math.pow(0.74, i); const w = 900 * k; const h = 1500 * k; const x = 540 - w / 2; const y = 1940 - h - (1 - k) * 700;
          return <path key={i} d={`M${x} ${y + h} V${y + w / 2} A${w / 2} ${w / 2} 0 0 1 ${x + w} ${y + w / 2} V${y + h}`}
            fill={i === 6 ? '#04070c' : 'none'} stroke={i % 2 ? WALL : WALL_SH} strokeWidth={70 * k + 6} />;
        })}
        <path d="M0 1920 L540 1200 L1080 1920 Z" fill={BLUE} opacity={0.12 * flick} />
        <path d="M90 1500 q30 -200 -10 -420 M990 1450 q-40 -200 10 -400" stroke={MOSS} strokeWidth="30" fill="none" opacity="0.5" />
      </svg>
    );
  }

  if (pose === 'jendela_bawah') {
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <Night id="ljb" />
        <path d="M60 0 L1020 0 L1100 1920 L-20 1920 Z" fill={WALL} stroke={INK} strokeWidth="12" />
        {Array.from({length: 16}, (_, i) => <line key={i} x1="0" y1={i * 125} x2="1080" y2={i * 125 + 20} stroke={WALL_SH} strokeWidth="4" />)}
        <Arch x={330} y={380} w={420} h={900} fill="#03050a" sw={16} />
        <line x1="540" y1="580" x2="540" y2="1280" stroke="#1a2230" strokeWidth="10" />
        <line x1="330" y1="900" x2="750" y2="900" stroke="#1a2230" strokeWidth="10" />
        <rect x="290" y="1280" width="500" height="60" fill={WALL_D} stroke={INK} strokeWidth="10" />
        <path d="M60 300 q80 300 20 700 M1020 200 q-80 300 -20 800" stroke={MOSS} strokeWidth="40" fill="none" opacity="0.55" />
        <path d="M0 1920 L540 1300 L1080 1920 Z" fill={BLUE} opacity={0.14 * flick} />
      </svg>
    );
  }

  if (pose === 'jendela_kaca') {
    // dari luar ke dalam jendela: bingkai lengkung besar, ruangan dalam biru kehijauan redup
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <rect width="1080" height="1920" fill={WALL} />
        {Array.from({length: 16}, (_, i) => <line key={i} x1="0" y1={i * 125} x2="1080" y2={i * 125} stroke={WALL_SH} strokeWidth="4" />)}
        <defs><radialGradient id="ljk" cx="0.5" cy="0.45" r="0.6"><stop offset="0" stopColor="#2c4a4e" /><stop offset="1" stopColor="#060b10" /></radialGradient></defs>
        <path d="M140 1560 V700 A400 400 0 0 1 940 700 V1560 Z" fill="url(#ljk)" stroke={INK} strokeWidth="18" />
        <rect x="100" y="1560" width="880" height="70" fill={WALL_D} stroke={INK} strokeWidth="12" />
        <path d="M0 0 h140 V1920 H0 Z M940 0 h140 V1920 H940 Z" fill={WALL_SH} opacity="0.5" />
        <path d="M150 400 q60 200 0 500" stroke={MOSS} strokeWidth="34" fill="none" opacity="0.6" />
      </svg>
    );
  }

  if (pose === 'tangga_keluar') {
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <rect width="1080" height="1920" fill="#0a0f14" />
        <path d="M0 0 L300 0 L360 1000 L0 1920 Z" fill="#2c3238" stroke={INK} strokeWidth="10" />
        <path d="M1080 0 L780 0 L720 1000 L1080 1920 Z" fill="#262b31" stroke={INK} strokeWidth="10" />
        <defs><radialGradient id="ltk" cx="0.5" cy="0.6" r="0.6"><stop offset="0" stopColor="#9cc6ea" /><stop offset="1" stopColor="#2a4a6a" /></radialGradient></defs>
        <path d="M380 860 V560 A160 160 0 0 1 700 560 V860 Z" fill="url(#ltk)" opacity={flick} stroke={INK} strokeWidth="12" />
        {Array.from({length: 9}, (_, i) => {
          const y = 860 + i * 120 + i * i * 4; const half = 170 + i * 48;
          return <rect key={i} x={540 - half} y={y} width={half * 2} height={30 + i * 3} fill={i % 2 ? '#3a4148' : '#434a52'} stroke={INK} strokeWidth="6" />;
        })}
        <path d="M380 860 L120 1920 L960 1920 L700 860 Z" fill={BLUE} opacity="0.12" />
        <path d="M300 200 q40 300 -10 600" stroke={MOSS} strokeWidth="26" fill="none" opacity="0.45" />
      </svg>
    );
  }

  // fasad: dua menara kembar berkubah + sayap kiri-kanan dengan deret lengkung, sorot biru dari bawah
  const tower = (cx: number) => (
    <g key={cx}>
      <rect x={cx - 90} y={520} width={180} height={720} fill={WALL} stroke={INK} strokeWidth="10" />
      <path d={`M${cx - 110} 530 Q${cx} 360 ${cx + 110} 530 Z`} fill={ROOF} stroke={INK} strokeWidth="10" />
      <line x1={cx} y1={400} x2={cx} y2={330} stroke={INK} strokeWidth="8" />
      <Arch x={cx - 45} y={620} w={90} h={170} />
      <Arch x={cx - 45} y={860} w={90} h={170} />
    </g>
  );
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <Night id="llf" />
      {/* sayap bangunan */}
      <rect x={-40} y={760} width={1160} height={480} fill={WALL_SH} stroke={INK} strokeWidth="10" />
      <path d="M-60 770 L540 700 L1140 770 Z" fill={ROOF} stroke={INK} strokeWidth="10" />
      {Array.from({length: 11}, (_, i) => (
        <g key={i}>
          <Arch x={-20 + i * 105} y={820} w={70} h={150} sw={6} />
          <Arch x={-20 + i * 105} y={1030} w={70} h={190} sw={6} />
        </g>
      ))}
      {tower(330)}{tower(750)}
      {/* pintu utama lengkung di tengah */}
      <rect x={430} y={880} width={220} height={360} fill={WALL} stroke={INK} strokeWidth="10" />
      <Arch x={470} y={960} w={140} h={280} />
      <path d="M-40 900 q60 120 10 300 M1120 880 q-60 140 -10 320" stroke={MOSS} strokeWidth="40" fill="none" opacity="0.5" />
      {/* halaman + sorot biru dari bawah */}
      <rect x={0} y={1240} width={1080} height={680} fill="#0c141c" />
      <path d="M200 1920 L330 520 L470 1920 Z M610 1920 L750 520 L880 1920 Z" fill={BLUE} opacity={0.11 * flick} />
      <ellipse cx={540} cy={1250} rx={600} ry={60} fill={BLUE} opacity={0.12 * flick} />
    </svg>
  );
};
export default LawangLuar;
