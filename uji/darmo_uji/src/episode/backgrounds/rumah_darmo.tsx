import React from 'react';
import type {AssetProps} from '../../engine/types';

// Rumah mewah dua lantai terbengkalai di kawasan elite Surabaya, malam, lampu jalan oranye natrium.
// pose: malam (wide fasad depan + pagar besi berkarat + pohon rimbun)
//       jalan (jalan perumahan terang, rumah modern kiri-kanan, ujung jalan gerbang gelap penuh ilalang)
//       jendela (POV dari seberang jalan mendongak ke jendela lantai 2; bayangan = prop di x≈560 y≈940)
//       samping (sisi luar bangunan: coretan dinding + tanaman rambat, lampu jalan)
const INK = '#08090b';
const WALL = '#6d6a5e', WALL_SH = '#4c4a42', WALL_D = '#3a3933', MOSS = '#2f3d2a', RUST = '#6b3a22';
const LAMP = '#ffb347';

const Sky: React.FC<{id: string}> = ({id}) => (
  <>
    <defs>
      <linearGradient id={id} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#05090b" /><stop offset="1" stopColor="#1a2b30" /></linearGradient>
    </defs>
    <rect width="1080" height="1920" fill={`url(#${id})`} />
  </>
);

const Lamp: React.FC<{x: number; y: number; h: number; flick: number; dir?: number}> = ({x, y, h, flick, dir = 1}) => (
  <g>
    <circle cx={x + dir * 70} cy={y} r={220} fill={LAMP} opacity={0.1 * flick} />
    <line x1={x} y1={y - 20} x2={x} y2={y + h} stroke="#15161a" strokeWidth="14" />
    <path d={`M${x} ${y - 20} Q${x + dir * 40} ${y - 40} ${x + dir * 70} ${y - 10}`} stroke="#15161a" strokeWidth="10" fill="none" />
    <ellipse cx={x + dir * 70} cy={y} rx="22" ry="10" fill="#ffe3a8" opacity={flick} />
  </g>
);

// fasad rumah (dipakai di beberapa varian), titik kiri-atas (ox, oy), skala k
const Facade: React.FC<{ox: number; oy: number; k: number; frame: number}> = ({ox, oy, k, frame}) => {
  const W = (n: number) => n * k;
  return (
    <g transform={`translate(${ox} ${oy})`}>
      {/* atap datar tebal + lisplang */}
      <rect x={W(-30)} y={W(0)} width={W(860)} height={W(50)} fill={WALL_D} stroke={INK} strokeWidth={W(10)} />
      {/* lantai 2 */}
      <rect x={W(0)} y={W(50)} width={W(800)} height={W(300)} fill={WALL} stroke={INK} strokeWidth={W(10)} />
      {/* balkon */}
      <rect x={W(180)} y={W(330)} width={W(440)} height={W(40)} fill={WALL_D} stroke={INK} strokeWidth={W(8)} />
      {Array.from({length: 11}, (_, i) => <line key={i} x1={W(200 + i * 40)} y1={W(300)} x2={W(200 + i * 40)} y2={W(330)} stroke={INK} strokeWidth={W(6)} />)}
      <line x1={W(180)} y1={W(300)} x2={W(620)} y2={W(300)} stroke={INK} strokeWidth={W(8)} />
      {/* jendela lantai 2 gelap, tanpa kaca */}
      {[60, 330, 600].map((x, i) => (
        <g key={i}>
          <rect x={W(x)} y={W(100)} width={W(140)} height={W(180)} fill="#030405" stroke={INK} strokeWidth={W(8)} />
          <path d={`M${W(x)} ${W(100)} l${W(50)} ${W(60)} l${W(-20)} ${W(40)}`} stroke="#22252a" strokeWidth={W(5)} fill="none" />
        </g>
      ))}
      {/* lantai 1 + pilar */}
      <rect x={W(0)} y={W(370)} width={W(800)} height={W(330)} fill={WALL_SH} stroke={INK} strokeWidth={W(10)} />
      {[40, 250, 510, 720].map((x, i) => (
        <g key={i}>
          <rect x={W(x)} y={W(370)} width={W(44)} height={W(330)} fill={WALL} stroke={INK} strokeWidth={W(8)} />
          <path d={`M${W(x + 10)} ${W(440)} l${W(14)} ${W(60)} l${W(-8)} ${W(50)}`} stroke={INK} strokeWidth={W(4)} fill="none" />
        </g>
      ))}
      <rect x={W(330)} y={W(470)} width={W(140)} height={W(230)} fill="#0a0806" stroke={INK} strokeWidth={W(8)} />
      <rect x={W(100)} y={W(450)} width={W(110)} height={W(140)} fill="#050607" stroke={INK} strokeWidth={W(7)} />
      <rect x={W(590)} y={W(450)} width={W(110)} height={W(140)} fill="#050607" stroke={INK} strokeWidth={W(7)} />
      {/* lumut & noda hujan */}
      <path d={`M${W(0)} ${W(50)} q${W(60)} ${W(80)} ${W(20)} ${W(200)} M${W(780)} ${W(60)} q${W(-40)} ${W(120)} ${W(10)} ${W(260)}`} stroke={MOSS} strokeWidth={W(26)} fill="none" opacity="0.8" />
      {Array.from({length: 8}, (_, i) => <line key={i} x1={W(80 + i * 95)} y1={W(52)} x2={W(80 + i * 95)} y2={W(120 + (i % 3) * 30)} stroke="#3b3a33" strokeWidth={W(6)} />)}
    </g>
  );
};

const Fence: React.FC<{y: number; frame: number}> = ({y}) => (
  <g>
    <rect x="0" y={y} width="1080" height="18" fill={RUST} stroke={INK} strokeWidth="6" />
    <rect x="0" y={y + 260} width="1080" height="18" fill={RUST} stroke={INK} strokeWidth="6" />
    {Array.from({length: 23}, (_, i) => (
      <g key={i}>
        <line x1={i * 48 + 10} y1={y - 40} x2={i * 48 + 10} y2={y + 330} stroke="#3a2418" strokeWidth="12" />
        <path d={`M${i * 48} ${y - 30} l10 -24 l10 24`} fill="#3a2418" />
      </g>
    ))}
  </g>
);

const Tree: React.FC<{cx: number; cy: number; r: number; frame: number; k?: number}> = ({cx, cy, r, frame, k = 0}) => (
  <g>
    {[[0, 0, 1], [-0.6, 0.3, 0.7], [0.6, 0.35, 0.75], [-0.2, -0.5, 0.65], [0.4, -0.4, 0.6]].map(([dx, dy, s], i) => (
      <circle key={i} cx={cx + dx * r + Math.sin(frame / 40 + i + k) * 6} cy={cy + dy * r} r={r * s} fill={i % 2 ? '#0b1510' : '#0f1c15'} />
    ))}
  </g>
);

const RumahDarmo: React.FC<AssetProps> = ({frame, pose = 'malam'}) => {
  const t = frame / 30;
  const flick = Math.sin(t * 19) > 0.95 ? 0.3 : 1;

  if (pose === 'jalan') {
    // jalan perumahan terang menyempit ke gerbang gelap di ujung (titik hilang 540, 980)
    const vx = 540, vy = 980;
    const house = (side: number, k: number, c: string) => {
      const x = side < 0 ? 540 - 470 * k - 260 * k : 540 + 470 * k;
      return (
        <g key={`${side}${k}`}>
          <rect x={x} y={vy - 380 * k} width={260 * k} height={380 * k + 60 * k} fill={c} stroke={INK} strokeWidth={6 * k + 2} />
          <path d={`M${x - 20 * k} ${vy - 380 * k} L${x + 130 * k} ${vy - 470 * k} L${x + 280 * k} ${vy - 380 * k} Z`} fill="#55443c" stroke={INK} strokeWidth={6 * k + 2} />
          <rect x={x + 40 * k} y={vy - 300 * k} width={70 * k} height={80 * k} fill="#ffe9b0" stroke={INK} strokeWidth={4 * k + 1} />
          <rect x={x + 150 * k} y={vy - 300 * k} width={70 * k} height={80 * k} fill="#ffe9b0" stroke={INK} strokeWidth={4 * k + 1} />
        </g>
      );
    };
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <defs>
          <linearGradient id="rdj" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stopColor="#3a4a52" /><stop offset="0.55" stopColor="#1a252a" /><stop offset="1" stopColor="#05080a" /></linearGradient>
          <radialGradient id="rdjd" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#000" stopOpacity="0.95" /><stop offset="1" stopColor="#000" stopOpacity="0" /></radialGradient>
        </defs>
        <rect width="1080" height="1920" fill="url(#rdj)" />
        {/* jalan aspal terang menyempit */}
        <path d={`M0 1920 L${vx - 60} ${vy + 60} L${vx + 60} ${vy + 60} L1080 1920 Z`} fill="#4a4f52" />
        <path d={`M540 1920 L540 ${vy + 60}`} stroke="#d9d4c0" strokeWidth="10" strokeDasharray="70 60" />
        {/* rumah modern terang kiri-kanan, makin kecil ke ujung */}
        {[1, 0.6, 0.36].map((k, i) => house(-1, k, ['#cfc6b0', '#b9b2a0', '#a39d8e'][i]))}
        {[1, 0.6, 0.36].map((k, i) => house(1, k, ['#c9c0aa', '#b5ae9c', '#a09a8b'][i]))}
        {[0.85, 0.5].map((k, i) => <Lamp key={i} x={540 + (i ? 260 : 430) * k + 40} y={vy - 420 * k} h={480 * k} flick={1} dir={-1} />)}
        {/* ujung: gerbang gelap + ilalang, cahaya meredup */}
        <circle cx={vx} cy={vy} r="260" fill="url(#rdjd)" />
        <rect x={vx - 70} y={vy - 120} width="140" height="180" fill="#030405" />
        {Array.from({length: 9}, (_, i) => <line key={i} x1={vx - 64 + i * 16} y1={vy - 130} x2={vx - 64 + i * 16} y2={vy + 60} stroke="#2a1a12" strokeWidth="5" />)}
        {Array.from({length: 14}, (_, i) => <path key={i} d={`M${vx - 90 + i * 13} ${vy + 64} q${Math.sin(t + i) * 6} -40 ${(i % 2 ? 8 : -8)} -70`} stroke="#18241a" strokeWidth="5" fill="none" />)}
      </svg>
    );
  }

  if (pose === 'jendela') {
    // mendongak dari seberang jalan: fasad besar miring perspektif, jendela lt2 di tengah (x 470–650, y 560–950)
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <Sky id="rdw" />
        <path d="M120 0 L960 0 L1000 1920 L80 1920 Z" fill={WALL} stroke={INK} strokeWidth="12" />
        <path d="M80 1100 H1000" stroke={INK} strokeWidth="14" />
        <rect x="60" y="1060" width="960" height="70" fill={WALL_D} stroke={INK} strokeWidth="10" />
        {/* jendela lantai 2 besar */}
        <defs><radialGradient id="rdwin" cx="0.5" cy="0.45" r="0.6"><stop offset="0" stopColor="#3b4a52" /><stop offset="1" stopColor="#0b0f12" /></radialGradient></defs>
        <rect x="440" y="540" width="240" height="420" fill="url(#rdwin)" stroke={INK} strokeWidth="14" />
        <line x1="560" y1="540" x2="560" y2="960" stroke="#1a1b1e" strokeWidth="12" />
        <path d="M440 540 L520 640 L490 720 M680 600 L630 700" stroke="#24272c" strokeWidth="6" fill="none" />
        {/* pantulan lampu jalan berkedip di bingkai */}
        <rect x="446" y="546" width="40" height="408" fill={LAMP} opacity={0.18 * flick} />
        {/* jendela lain + lumut */}
        <rect x="170" y="600" width="170" height="320" fill="#040506" stroke={INK} strokeWidth="10" />
        <rect x="780" y="600" width="170" height="320" fill="#040506" stroke={INK} strokeWidth="10" />
        <path d="M120 200 q80 200 30 500 M960 150 q-60 260 10 600" stroke={MOSS} strokeWidth="40" fill="none" opacity="0.8" />
        {/* lampu jalan menyorot dari bawah kanan */}
        <path d="M1080 1920 L1080 1300 L300 1920 Z" fill={LAMP} opacity={0.12 * flick} />
        <Tree cx={-40} cy={250} r={260} frame={frame} />
        {/* pagar besi berkarat di bawah (kita di seberang jalan) */}
        <Fence y={1400} frame={frame} />
      </svg>
    );
  }

  if (pose === 'samping') {
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <Sky id="rds" />
        {/* dinding samping memanjang perspektif */}
        <path d="M-20 520 L1100 760 L1100 1500 L-20 1560 Z" fill={WALL_SH} stroke={INK} strokeWidth="12" />
        <path d="M-20 520 L1100 760 L1100 700 L-20 440 Z" fill={WALL_D} stroke={INK} strokeWidth="10" />
        {[[120, 700], [420, 760], [720, 820]].map(([x, y], i) => (
          <rect key={i} x={x} y={y} width={150 - i * 10} height={220 - i * 10} fill="#040506" stroke={INK} strokeWidth="9" />
        ))}
        {/* coretan dinding (bentuk huruf abstrak, tidak terbaca) */}
        <path d="M150 1160 q40 -80 80 0 t80 0 M320 1180 l40 -90 l30 90 m-60 -40 h50 M450 1150 c40 -60 90 40 40 70 c-40 30 -60 -20 -10 -40" stroke="#b33a3a" strokeWidth="14" fill="none" strokeLinecap="round" />
        <path d="M620 1200 q60 -100 120 -10 q40 60 100 -30 M650 1300 h180" stroke="#3a6ab3" strokeWidth="12" fill="none" strokeLinecap="round" />
        {/* tanaman rambat merambat dari tanah */}
        {[60, 380, 900].map((x, i) => (
          <g key={i}>
            <path d={`M${x} 1520 q${40 + i * 10} -300 ${-20} -560 q-30 -200 40 -340`} stroke="#1f3320" strokeWidth="16" fill="none" />
            {Array.from({length: 10}, (_, j) => <circle key={j} cx={x + Math.sin(j * 1.7) * 40} cy={1480 - j * 85} r={26 + (j % 3) * 6} fill={j % 2 ? '#22381f' : '#2b4426'} />)}
          </g>
        ))}
        {/* trotoar + lampu jalan */}
        <path d="M-20 1560 L1100 1500 L1100 1920 L-20 1920 Z" fill="#232628" />
        <Lamp x={980} y={380} h={1200} flick={flick} dir={-1} />
        <path d="M910 390 L300 1560 L1100 1540 Z" fill={LAMP} opacity={0.09 * flick} />
      </svg>
    );
  }

  // malam: wide fasad depan
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <Sky id="rdm" />
      <circle cx="220" cy="260" r="60" fill="#d6dcd0" opacity="0.5" />
      <Facade ox={140} oy={560} k={1} frame={frame} />
      <Tree cx={120} cy={720} r={260} frame={frame} />
      <Tree cx={1000} cy={640} r={240} frame={frame} k={2} />
      {/* halaman semak liar */}
      <rect x="0" y="1260" width="1080" height="660" fill="#141c17" />
      {Array.from({length: 26}, (_, i) => <path key={i} d={`M${i * 42} 1300 q${Math.sin(t + i) * 8} -60 ${(i % 2 ? 14 : -14)} -110`} stroke="#1d2b20" strokeWidth="10" fill="none" />)}
      <Fence y={1160} frame={frame} />
      <Lamp x={1020} y={760} h={900} flick={flick} dir={-1} />
      <path d="M950 770 L500 1920 L1080 1920 L1080 760 Z" fill={LAMP} opacity={0.08 * flick} />
    </svg>
  );
};
export default RumahDarmo;
