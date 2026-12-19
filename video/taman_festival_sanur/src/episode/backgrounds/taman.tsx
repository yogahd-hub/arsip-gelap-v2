import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#0a0e0c';
const LUMUT = '#4f7a3a', LUMUT_D = '#2c4a22', BIRU = '#0e2a44', BIRU_L = '#2a5a80', BETON = '#5a5e58', BETON_D = '#3a3e3a', KARAT = '#8a4a22';

// Taman Festival Sanur (taman hiburan terbengkalai, Bali): beton lembap berlumut hijau, beringin raksasa dengan akar gantung,
// malam biru gelap. pose: gerbang | papan | tiket | patung | lorong | teater_dalam | genangan | kolam | bayangan | jendela | koridor
// | pilar | dinding_retak | panggung | kursi | gelap_biru | kios | dinding_lumut | pintu_akar | celah_mata

const Langit: React.FC<{f: number; bulan?: boolean}> = ({f, bulan = true}) => (
  <g>
    <defs><linearGradient id="tm-l" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#03070e" /><stop offset="1" stopColor={BIRU} /></linearGradient></defs>
    <rect width="1080" height="1920" fill="url(#tm-l)" />
    {bulan && <><circle cx="820" cy="300" r="70" fill="#c8d8e8" opacity="0.8" /><circle cx="820" cy="300" r="160" fill="#8ab0d0" opacity="0.12" /></>}
    {[[120, 200], [400, 120], [600, 380], [950, 520], [260, 460]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="3" fill="#d8e8ff" opacity={0.3 + 0.3 * Math.sin(f / 9 + i)} />)}
  </g>
);
const Beringin: React.FC<{x: number; y: number; s: number; f: number}> = ({x, y, s, f}) => {
  const sw = Math.sin(f / 35) * 6;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <path d="M-90 0 Q-70 -200 -110 -420 Q-40 -400 0 -440 Q40 -400 110 -420 Q70 -200 90 0 Z" fill="#2a2018" stroke={INK} strokeWidth="9" />
      <path d="M-60 0 Q-50 -150 -70 -300 M20 0 Q30 -200 10 -380" stroke="#1a140e" strokeWidth="10" fill="none" />
      <g transform={`translate(${sw} 0)`}>
        <ellipse cx="0" cy="-560" rx="380" ry="190" fill={LUMUT_D} stroke={INK} strokeWidth="9" />
        <ellipse cx="-200" cy="-520" rx="200" ry="120" fill="#24401c" />
        <ellipse cx="200" cy="-520" rx="200" ry="120" fill="#24401c" />
        <ellipse cx="0" cy="-620" rx="260" ry="120" fill="#335a28" />
        {Array.from({length: 14}, (_, i) => <path key={i} d={`M${-300 + i * 46} -440 Q${-300 + i * 46 + Math.sin(f / 25 + i) * 8} ${-260 + (i % 3) * 40} ${-302 + i * 46} ${-120 + (i % 4) * 60}`} stroke="#3a2c1e" strokeWidth="5" fill="none" />)}
      </g>
    </g>
  );
};
const Rumput: React.FC<{y: number; f: number; h?: number; c?: string}> = ({y, f, h = 160, c = '#2a4422'}) => (
  <g>{Array.from({length: 46}, (_, i) => <path key={i} d={`M${i * 24} ${y} Q${i * 24 + 6 + Math.sin(f / 20 + i) * 10} ${y - h * 0.6} ${i * 24 + Math.sin(f / 18 + i) * 18 + (i % 2 ? 14 : -10)} ${y - h - (i % 3) * 40}`} stroke={i % 2 ? c : '#3a5a2a'} strokeWidth="7" fill="none" />)}</g>
);
const Lumut: React.FC<{pts: number[][]}> = ({pts}) => <g>{pts.map(([x, y, r], i) => <ellipse key={i} cx={x} cy={y} rx={r} ry={r * 0.5} fill={i % 2 ? LUMUT : '#3e6a2e'} opacity="0.85" />)}</g>;
const Kabut: React.FC<{y: number; f: number; o?: number}> = ({y, f, o = 0.3}) => (
  <g opacity={o}><ellipse cx={540 + Math.sin(f / 40) * 60} cy={y} rx="700" ry="90" fill={BIRU_L} /><ellipse cx={420 - Math.sin(f / 30) * 50} cy={y + 130} rx="620" ry="70" fill="#4a7aa0" opacity="0.6" /></g>
);

const Taman: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const m = pose ?? 'gerbang';
  const T = f / Math.max(1, D);
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920">{c}</svg>;

  if (m === 'gerbang') return svg(<>
    <Langit f={f} />
    <Beringin x={150} y={1300} s={1.1} f={f} /><Beringin x={960} y={1280} s={1.2} f={f + 40} />
    <rect y="1250" width="1080" height="670" fill="#0e1a12" />
    {/* gerbang besar: dua tiang beton + lengkung nama */}
    <rect x="160" y="620" width="120" height="760" fill={BETON_D} stroke={INK} strokeWidth="10" /><rect x="800" y="620" width="120" height="760" fill={BETON_D} stroke={INK} strokeWidth="10" />
    <path d="M140 640 Q540 420 940 640 V720 Q540 520 140 720 Z" fill={BETON} stroke={INK} strokeWidth="10" />
    {['T', 'A', 'M', 'A', 'N', ' ', 'F', 'E', 'S', 'T', 'I', 'V', 'A', 'L'].map((c, i) => <text key={i} x={240 + i * 46} y={650 - Math.sin((i / 13) * Math.PI) * 90} textAnchor="middle" fontFamily="Arial, sans-serif" fontWeight="900" fontSize="48" fill={i % 4 === 1 ? '#3a3a34' : '#b8a888'} opacity={i === 8 ? 0.2 : 0.85}>{c}</text>)}
    {/* daun gerbang besi berkarat */}
    {[0, 1].map((k) => <g key={k} transform={`translate(${k ? 540 : 280} 780)`}>
      <rect x="0" y="0" width="260" height="600" fill="none" stroke={KARAT} strokeWidth="14" />
      {Array.from({length: 7}, (_, i) => <line key={i} x1={20 + i * 37} y1="0" x2={20 + i * 37} y2="600" stroke={KARAT} strokeWidth="10" />)}
      <line x1="0" y1="200" x2="260" y2="200" stroke={KARAT} strokeWidth="12" /><line x1="0" y1="420" x2="260" y2="420" stroke={KARAT} strokeWidth="12" />
    </g>)}
    {/* akar & semak menutupi */}
    {Array.from({length: 9}, (_, i) => <path key={i} d={`M${160 + i * 90} 600 Q${180 + i * 90 + Math.sin(f / 30 + i) * 10} 900 ${150 + i * 95} ${1100 + (i % 3) * 120}`} stroke="#3a2c1e" strokeWidth={10 - (i % 3) * 2} fill="none" />)}
    <Lumut pts={[[220, 700, 70], [860, 760, 80], [540, 560, 90], [300, 1300, 100], [800, 1320, 90]]} />
    {[[200, 1400, 160], [520, 1440, 200], [880, 1400, 180]].map(([x, y, r], i) => <ellipse key={i} cx={x} cy={y} rx={r} ry={r * 0.6} fill="#16281a" stroke={INK} strokeWidth="6" />)}
    <Rumput y={1500} f={f} />
    <Kabut y={1350} f={f} o={0.35} />
  </>);

  if (m === 'papan') return svg(<>
    <Langit f={f} bulan={false} />
    <rect y="900" width="1080" height="1020" fill="#0e1a12" />
    <rect x="510" y="900" width="40" height="700" fill="#4a3a2a" stroke={INK} strokeWidth="8" />
    <g transform="rotate(-6 540 760)">
      <rect x="170" y="560" width="740" height="400" rx="14" fill="#3a6a8a" stroke={INK} strokeWidth="14" />
      <rect x="170" y="560" width="740" height="400" rx="14" fill="#c8c0a8" opacity="0.35" />
      <text x="540" y="690" textAnchor="middle" fontFamily="Arial, sans-serif" fontWeight="900" fontSize="64" fill="#e8e0c8" opacity="0.55">PETA TAMAN</text>
      {[[260, 760, 'TEATER'], [260, 830, 'KOLAM'], [600, 760, 'KIOS'], [600, 830, 'PANTAI']].map(([x, y, t], i) => <g key={i}><path d={`M${x} ${y as number - 16} l30 16 l-30 16 Z`} fill="#e8e0c8" opacity="0.5" /><text x={(x as number) + 50} y={(y as number) + 14} fontFamily="Arial, sans-serif" fontWeight="700" fontSize="40" fill="#e8e0c8" opacity="0.5">{t}</text></g>)}
      <path d="M300 560 L340 700 L300 820 L360 960 M760 560 L720 680 L780 790" stroke={INK} strokeWidth="9" fill="none" />
      <Lumut pts={[[200, 900, 70], [880, 600, 60]]} />
    </g>
    <Rumput y={1500} f={f} h={600} />
    <Rumput y={1700} f={f + 20} h={500} c="#1e3418" />
    <rect width="1080" height="1920" fill="#000" opacity="0.2" />
  </>);

  if (m === 'tiket') return svg(<>
    <Langit f={f} bulan={false} />
    <rect x="80" y="500" width="920" height="1100" fill="#7a8a88" stroke={INK} strokeWidth="12" />
    <path d="M60 500 L540 320 L1020 500 Z" fill="#5a4a3a" stroke={INK} strokeWidth="12" />
    <path d="M60 500 L300 410 L340 450 Z" fill="#0a0e0c" />
    {/* cat mengelupas */}
    {[[200, 700, 120], [700, 620, 90], [820, 1100, 130], [300, 1300, 110]].map(([x, y, r], i) => <path key={i} d={`M${x - r} ${y} q${r * 0.4} ${-r * 0.6} ${r} ${-r * 0.2} q${r * 0.6} ${r * 0.3} ${r} ${r * 0.8} q${-r * 0.5} ${r * 0.4} ${-r * 1.2} ${r * 0.1} Z`} fill="#4a4e48" />)}
    {/* loket */}
    {[180, 440, 700].map((x) => <g key={x}><rect x={x} y="760" width="200" height="220" fill="#06080a" stroke={INK} strokeWidth="9" /><line x1={x} y1="860" x2={x + 200} y2="860" stroke={BETON_D} strokeWidth="8" /><path d={`M${x + 30} 780 L${x + 90} 880 L${x + 60} 960`} stroke="#4a5a60" strokeWidth="5" fill="none" /></g>)}
    <text x="540" y="700" textAnchor="middle" fontFamily="Arial, sans-serif" fontWeight="900" fontSize="80" fill="#3a3e3a" opacity="0.7">TIKET</text>
    {/* coretan dinding */}
    <path d="M180 1160 q60 -60 120 0 t120 0 M520 1200 l60 -80 l40 80 l60 -80 M740 1180 q40 -80 100 -20 q-20 60 -80 40" stroke="#b82a3a" strokeWidth="12" fill="none" opacity="0.75" />
    <path d="M220 1300 h180 M600 1320 q60 -40 120 0" stroke="#2a8a6a" strokeWidth="12" fill="none" opacity="0.7" />
    <Lumut pts={[[120, 1500, 120], [960, 1450, 110], [540, 1580, 90]]} />
    <rect x="0" y="1600" width="1080" height="320" fill="#1a2018" />
    <rect width="1080" height="1920" fill={BIRU} opacity="0.35" />
  </>);

  if (m === 'patung') return svg(<>
    <Langit f={f} />
    {/* patung batu besar dari bawah: sosok penari/dewa berlumut, siluet */}
    <path d="M200 1920 L260 1500 H820 L880 1920 Z" fill="#2a2e2a" stroke={INK} strokeWidth="12" />
    <rect x="300" y="1380" width="480" height="140" fill="#363a36" stroke={INK} strokeWidth="10" />
    <g fill="#1e2420" stroke={INK} strokeWidth="10">
      <path d="M380 1380 Q360 1000 420 760 L660 760 Q720 1000 700 1380 Z" />
      <path d="M420 800 Q300 700 250 520 L300 500 Q360 640 460 720 Z" />
      <path d="M660 800 Q780 700 830 520 L780 500 Q720 640 620 720 Z" />
      <ellipse cx="540" cy="640" rx="110" ry="130" />
      <path d="M440 560 L470 420 L510 520 L540 380 L570 520 L610 420 L640 560 Z" />
    </g>
    <circle cx="500" cy="640" r="14" fill="#0a0e0c" /><circle cx="580" cy="640" r="14" fill="#0a0e0c" />
    <Lumut pts={[[450, 900, 80], [640, 1100, 70], [540, 700, 50], [380, 1300, 90], [300, 560, 40], [800, 540, 40]]} />
    <ellipse cx="540" cy="400" rx="400" ry="200" fill="#8ab0d0" opacity="0.08" />
  </>);

  if (m === 'lorong') return svg(<>
    <Langit f={f} />
    <Beringin x={120} y={1200} s={1.3} f={f} /><Beringin x={980} y={1180} s={1.3} f={f + 30} />
    {/* gedung teater di ujung */}
    <rect x="320" y="700" width="440" height="420" fill={BETON_D} stroke={INK} strokeWidth="10" />
    <path d="M300 710 Q540 560 780 710 Z" fill="#4a4e48" stroke={INK} strokeWidth="10" />
    <path d="M470 1120 V900 Q540 840 610 900 V1120 Z" fill="#020404" />
    <text x="540" y="790" textAnchor="middle" fontFamily="Arial, sans-serif" fontWeight="900" fontSize="44" fill="#8a8a7a" opacity="0.5">TEATER</text>
    {/* lorong terbuka beratap */}
    <path d="M0 1920 L430 1120 H650 L1080 1920 Z" fill="#2a2e28" stroke={INK} strokeWidth="8" />
    {[0.15, 0.4, 0.62, 0.8].map((k) => { const y = 1920 - 800 * k; const xl = 430 * k, xr = 1080 - 430 * k; return <g key={k}><rect x={xl - 14 * (1 - k) - 6} y={y - 700 * (1 - k * 0.5)} width={28 * (1 - k) + 12} height={700 * (1 - k * 0.5)} fill={BETON} stroke={INK} strokeWidth="6" /><rect x={xr - 14 * (1 - k) - 6} y={y - 700 * (1 - k * 0.5)} width={28 * (1 - k) + 12} height={700 * (1 - k * 0.5)} fill={BETON} stroke={INK} strokeWidth="6" /></g>; })}
    <Lumut pts={[[300, 1700, 120], [760, 1650, 100], [540, 1500, 70]]} />
    <Kabut y={1300} f={f} o={0.3} />
  </>);

  if (m === 'teater_dalam') return svg(<>
    <rect width="1080" height="1920" fill="#060a0c" />
    {/* atap jebol: langit terlihat */}
    <path d="M300 0 L420 300 L620 260 L760 0 Z" fill={BIRU} /><circle cx="560" cy="120" r="40" fill="#c8d8e8" opacity="0.6" />
    <path d="M300 0 L420 300 L620 260 L760 0" stroke={INK} strokeWidth="12" fill="none" />
    <path d="M420 300 L540 1500 L620 260 Z" fill="#8ab0d0" opacity="0.08" />
    {/* deret kursi beton bertingkat */}
    {Array.from({length: 7}, (_, i) => { const y = 900 + i * 140, w = 500 + i * 90; return <g key={i}><rect x={540 - w / 2} y={y} width={w} height="50" fill={i % 2 ? BETON_D : '#4a4e48'} stroke={INK} strokeWidth="7" /><rect x={540 - w / 2} y={y + 50} width={w} height="60" fill="#1e221e" /></g>; })}
    <Lumut pts={[[300, 960, 90], [740, 1100, 110], [460, 1380, 120], [820, 1520, 100], [200, 1600, 90]]} />
    {/* akar gantung di depan kamera */}
    {Array.from({length: 16}, (_, i) => <path key={i} d={`M${i * 72} -20 Q${i * 72 + Math.sin(f / 25 + i) * 20} ${700 + (i % 4) * 200} ${i * 72 + (i % 2 ? 30 : -30)} ${1100 + (i % 5) * 160}`} stroke={i % 3 ? '#2e2418' : '#3e3020'} strokeWidth={12 + (i % 3) * 6} fill="none" opacity={i % 4 === 0 ? 1 : 0.85} />)}
    <rect width="1080" height="1920" fill={BIRU} opacity="0.2" />
  </>);

  if (m === 'genangan') return svg(<>
    <rect width="1080" height="1920" fill="#3a3e38" />
    {[[100, 300], [600, 200], [900, 700], [200, 1500], [800, 1700]].map(([x, y], i) => <path key={i} d={`M${x} ${y} l80 120 l-40 90 l100 140`} stroke={INK} strokeWidth="9" fill="none" />)}
    <Lumut pts={[[150, 400, 100], [920, 1300, 120], [300, 1750, 110]]} />
    <path d="M160 700 Q400 560 760 640 Q980 760 900 1100 Q760 1340 420 1300 Q120 1220 160 700 Z" fill={BIRU} stroke={INK} strokeWidth="8" />
    <clipPath id="tm-gen"><path d="M160 700 Q400 560 760 640 Q980 760 900 1100 Q760 1340 420 1300 Q120 1220 160 700 Z" /></clipPath>
    <g clipPath="url(#tm-gen)">
      <rect x="100" y="560" width="900" height="800" fill="#0a1a30" />
      <circle cx="620" cy="900" r="70" fill="#c8d8e8" opacity="0.7" />
      {[[300, 800], [460, 1100], [760, 1000], [380, 960]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="4" fill="#d8e8ff" opacity="0.6" />)}
      <path d="M160 760 Q300 820 260 980 M820 700 Q740 820 800 960" stroke="#1a2a1a" strokeWidth="30" fill="none" />
      {[0, 1, 2].map((i) => <ellipse key={i} cx="500" cy="950" rx={(f * 3 + i * 80) % 260} ry={((f * 3 + i * 80) % 260) * 0.4} fill="none" stroke="#8ab0d0" strokeWidth="3" opacity={1 - ((f * 3 + i * 80) % 260) / 260} />)}
    </g>
    <ellipse cx="500" cy={600 + ((f * 9) % 340)} rx="8" ry="14" fill="#a8c8e8" opacity="0.7" />
    <rect width="1080" height="1920" fill="#000" opacity="0.25" />
  </>);

  if (m === 'kolam') return svg(<>
    <Langit f={f} bulan={false} />
    <rect y="700" width="1080" height="1220" fill="#1a221a" />
    <path d="M80 900 H1000 L940 1500 H140 Z" fill="#5a5e58" stroke={INK} strokeWidth="12" />
    <path d="M120 940 H960 L910 1460 H170 Z" fill="#3a4a2a" />
    <path d="M170 1460 Q300 1300 520 1340 Q760 1280 910 1460 Z" fill="#2e4a1e" />
    {[[260, 1200], [600, 1150], [800, 1300], [420, 1380]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="90" ry="26" fill="#4a6a2a" opacity="0.8" />)}
    {/* ranting patah */}
    {[[220, 1250, 30], [500, 1300, -20], [700, 1200, 15], [820, 1380, -35], [360, 1150, 50]].map(([x, y, a], i) => <g key={i} transform={`rotate(${a} ${x} ${y})`}><path d={`M${x - 110} ${y} H${x + 110} M${x - 30} ${y} l-30 -40 M${x + 50} ${y} l30 -36`} stroke="#3a2a1a" strokeWidth="11" strokeLinecap="round" /></g>)}
    <Lumut pts={[[120, 900, 70], [980, 950, 80]]} />
    <Rumput y={920} f={f} h={140} />
    <rect width="1080" height="1920" fill={BIRU} opacity="0.3" />
  </>);

  if (m === 'bayangan') {
    const sw = Math.sin(f / 30) * 20;
    return svg(<>
      <rect width="1080" height="1920" fill="#4a4e46" />
      {Array.from({length: 10}, (_, i) => <line key={i} x1="0" y1={i * 200} x2="1080" y2={i * 200} stroke="#3a3e38" strokeWidth="8" />)}
      {Array.from({length: 6}, (_, i) => <line key={i} x1={i * 200} y1="0" x2={i * 200} y2="1920" stroke="#3a3e38" strokeWidth="8" />)}
      <Lumut pts={[[200, 300, 90], [900, 1200, 110], [400, 1700, 100]]} />
      <rect x="780" y="0" width="300" height="700" fill="#2a2e2a" stroke={INK} strokeWidth="10" />
      {/* bayangan panjang beringin */}
      <g transform={`translate(${sw} 0)`} opacity="0.8">
        <path d="M-60 1920 Q40 1400 200 1000 Q260 800 220 600 Q120 420 340 260 Q560 120 760 260 Q900 380 800 560 Q700 760 420 820 Q320 1200 260 1920 Z" fill="#06080a" />
        {Array.from({length: 7}, (_, i) => <path key={i} d={`M${380 + i * 60} 780 Q${390 + i * 60} 1000 ${370 + i * 62} 1200`} stroke="#06080a" strokeWidth="10" />)}
      </g>
      <rect width="1080" height="1920" fill={BIRU} opacity="0.35" />
    </>);
  }

  if (m === 'jendela') {
    const sw = Math.sin(f / 22) * 10;
    return svg(<>
      <rect width="1080" height="1920" fill="#3a3e38" />
      <Lumut pts={[[150, 400, 120], [920, 1500, 140], [800, 300, 90]]} />
      <rect x="200" y="560" width="680" height="800" fill="#05070a" stroke={INK} strokeWidth="14" />
      <rect x="230" y="590" width="620" height="740" fill={BIRU} opacity="0.4" />
      <g transform={`rotate(${sw} 220 960)`}>
        <rect x="220" y="580" width="330" height="760" fill="none" stroke={KARAT} strokeWidth="18" />
        {[0, 1, 2].map((i) => <line key={i} x1={220 + (i + 1) * 82} y1="580" x2={220 + (i + 1) * 82} y2="1340" stroke={KARAT} strokeWidth="12" />)}
        {[0, 1, 2, 3].map((i) => <line key={'h' + i} x1="220" y1={580 + (i + 1) * 152} x2="550" y2={580 + (i + 1) * 152} stroke={KARAT} strokeWidth="12" />)}
        {[[280, 700], [450, 1000], [300, 1200]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="18" fill="#b8622a" opacity="0.8" />)}
      </g>
      <g>
        <rect x="550" y="580" width="330" height="760" fill="none" stroke={KARAT} strokeWidth="18" />
        {[0, 1, 2].map((i) => <line key={i} x1={550 + (i + 1) * 82} y1="580" x2={550 + (i + 1) * 82} y2="1340" stroke={KARAT} strokeWidth="12" />)}
        {[0, 1, 2, 3].map((i) => <line key={'h' + i} x1="550" y1={580 + (i + 1) * 152} x2="880" y2={580 + (i + 1) * 152} stroke={KARAT} strokeWidth="12" />)}
      </g>
      <rect x="180" y="1360" width="720" height="40" fill={BETON} stroke={INK} strokeWidth="9" />
      <rect width="1080" height="1920" fill={BIRU} opacity="0.3" />
    </>);
  }

  if (m === 'koridor' || m === 'pilar') return svg(<>
    <rect width="1080" height="1920" fill="#05080c" />
    {/* atap teater beton di atas */}
    <path d="M0 0 H1080 V360 L700 700 H380 L0 360 Z" fill="#2a2e2a" stroke={INK} strokeWidth="10" />
    <path d="M0 1920 L380 1080 H700 L1080 1920 Z" fill="#262a24" stroke={INK} strokeWidth="8" />
    <rect x="380" y="700" width="320" height="380" fill="#020406" />
    <path d="M0 360 L380 700 V1080 L0 1920 Z" fill="#1a1e1a" />
    {[0.2, 0.45, 0.68].map((k) => <g key={k}>
      <rect x={1080 - 380 * k - 40 * (1 - k) - 8} y={360 + 340 * k} width={80 * (1 - k) + 16} height={1560 - 840 * k} fill={BETON} stroke={INK} strokeWidth="7" />
    </g>)}
    {m === 'pilar' && <>
      <rect x="0" y="0" width="200" height="1920" fill={BETON} stroke={INK} strokeWidth="12" />
      <rect x="150" y="0" width="50" height="1920" fill="#3a3e38" />
      <rect x="880" y="0" width="200" height="1920" fill={BETON} stroke={INK} strokeWidth="12" />
      <rect x="880" y="0" width="50" height="1920" fill="#3a3e38" />
      <Lumut pts={[[100, 1500, 90], [980, 900, 80], [60, 600, 60]]} />
      <path d="M200 1500 H880" stroke="#0a0e0c" strokeWidth="6" />
    </>}
    <Lumut pts={[[200, 1700, 120], [880, 1600, 100]]} />
    <Kabut y={1200} f={f} o={0.55} />
    <Kabut y={1550} f={f + 50} o={0.45} />
  </>);

  if (m === 'dinding_retak') return svg(<>
    <rect width="1080" height="1920" fill="#4a4e46" />
    <rect x="540" y="0" width="540" height="1920" fill="#06080a" />
    <rect x="520" y="0" width="40" height="1920" fill="#5a5e56" stroke={INK} strokeWidth="8" />
    <path d="M300 0 L340 300 L260 520 L380 760 L300 1000 L420 1240 L360 1500" stroke={INK} strokeWidth="14" fill="none" />
    <path d="M340 300 L520 380 M380 760 L180 840 M420 1240 L540 1300" stroke={INK} strokeWidth="8" />
    <Lumut pts={[[150, 300, 120], [200, 1100, 140], [420, 1600, 100]]} />
    <rect width="1080" height="1920" fill={BIRU} opacity="0.3" />
  </>);

  if (m === 'panggung' || m === 'kursi') {
    const kursi = m === 'kursi';
    return svg(<>
      <Langit f={f} />
      <Beringin x={540} y={kursi ? 1000 : 1100} s={kursi ? 2 : 1.7} f={f} />
      {!kursi && <>
        <path d="M120 1100 H960 L1020 1300 H60 Z" fill={BETON} stroke={INK} strokeWidth="12" />
        <rect x="60" y="1300" width="960" height="120" fill={BETON_D} stroke={INK} strokeWidth="10" />
        <Lumut pts={[[200, 1180, 90], [800, 1220, 100], [500, 1360, 80]]} />
      </>}
      {/* kursi beton bertingkat */}
      {Array.from({length: kursi ? 4 : 3}, (_, i) => { const y = (kursi ? 1150 : 1500) + i * 140, w = 760 + i * 120; return <g key={i}><rect x={540 - w / 2} y={y} width={w} height="56" fill={i % 2 ? BETON_D : '#4e524c'} stroke={INK} strokeWidth="8" /><rect x={540 - w / 2} y={y + 56} width={w} height="70" fill="#1a1e1a" /><Lumut pts={[[540 - w / 3, y + 20, 60], [540 + w / 4, y + 30, 70]]} /></g>; })}
      <Kabut y={kursi ? 1200 : 1350} f={f} o={0.3} />
      <rect width="1080" height="1920" fill={BIRU} opacity="0.2" />
    </>);
  }

  if (m === 'gelap_biru') return svg(<>
    <rect width="1080" height="1920" fill="#03070c" />
    <ellipse cx="540" cy="300" rx="700" ry="320" fill={BIRU_L} opacity="0.2" />
  </>);

  if (m === 'kios') return svg(<>
    <Langit f={f} />
    <rect y="1000" width="1080" height="920" fill="#121c14" />
    {[120, 380, 640, 900].map((x, i) => <g key={x}>
      <rect x={x - 100} y={860 + (i % 2) * 30} width="200" height="300" fill="none" stroke={BETON} strokeWidth="18" />
      <rect x={x - 100} y={1060 + (i % 2) * 30} width="200" height="100" fill={BETON_D} stroke={INK} strokeWidth="8" />
      <path d={`M${x - 110} ${860 + (i % 2) * 30} L${x - 40} ${820 + (i % 2) * 30}`} stroke={KARAT} strokeWidth="10" />
      <Lumut pts={[[x - 60, 1080 + (i % 2) * 30, 50]]} />
    </g>)}
    <Rumput y={1260} f={f} h={260} />
    <Rumput y={1500} f={f + 30} h={360} c="#1e3418" />
    <ellipse cx="820" cy="900" rx="500" ry="300" fill="#8ab0d0" opacity="0.06" />
  </>);

  if (m === 'dinding_lumut') return svg(<>
    <Langit f={f} bulan={false} />
    <rect x="0" y="400" width="1080" height="1000" fill={BETON} stroke={INK} strokeWidth="12" />
    {Array.from({length: 5}, (_, i) => <line key={i} x1="0" y1={400 + i * 200} x2="1080" y2={400 + i * 200} stroke={BETON_D} strokeWidth="8" />)}
    <Lumut pts={[[150, 520, 160], [500, 700, 200], [880, 560, 170], [300, 1000, 180], [760, 1100, 200], [100, 1300, 140], [980, 1300, 150]]} />
    {Array.from({length: 10}, (_, i) => <path key={i} d={`M${60 + i * 100} 600 q10 60 0 120`} stroke={LUMUT} strokeWidth="8" opacity="0.7" />)}
    {/* pagar pembatas roboh */}
    <rect y="1400" width="1080" height="520" fill="#14201a" />
    <g transform="rotate(14 300 1450)">
      <rect x="40" y="1430" width="640" height="18" fill={KARAT} stroke={INK} strokeWidth="5" />
      {Array.from({length: 8}, (_, i) => <rect key={i} x={60 + i * 80} y="1300" width="14" height="180" fill={KARAT} stroke={INK} strokeWidth="4" />)}
    </g>
    <rect x="720" y="1280" width="16" height="200" fill={KARAT} transform="rotate(-40 728 1480)" />
    <Rumput y={1700} f={f} h={200} />
    <rect width="1080" height="1920" fill={BIRU} opacity="0.3" />
  </>);

  if (m === 'pintu_akar' || m === 'celah_mata') {
    const mata = m === 'celah_mata';
    const glow = 0.6 + 0.4 * Math.sin(f / 7);
    const eyes = 1;
    return svg(<>
      <rect width="1080" height="1920" fill="#2a2e2a" />
      <Lumut pts={[[150, 300, 140], [930, 600, 120], [150, 1500, 120]]} />
      {/* pintu besi dua daun tertutup */}
      <rect x="200" y="420" width="680" height="1180" fill="#4a3a2a" stroke={INK} strokeWidth="14" />
      <rect x="220" y="440" width="300" height="1140" fill="#5a4630" stroke={INK} strokeWidth="8" />
      <rect x="560" y="440" width="300" height="1140" fill="#5a4630" stroke={INK} strokeWidth="8" />
      {[[300, 600], [700, 900], [380, 1300], [760, 1400]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="28" fill={KARAT} opacity="0.8" />)}
      {/* celah tengah */}
      <rect x={mata ? 440 : 520} y="440" width={mata ? 200 : 40} height="1140" fill="#000" />

      {/* akar beringin melilit */}
      {Array.from({length: 9}, (_, i) => <path key={i} d={`M${-40 + i * 140} -20 Q${200 + i * 60} ${500 + i * 40} ${100 + i * 100} ${900 + (i % 3) * 150} Q${i * 120} ${1300} ${60 + i * 120} 1950`} stroke={i % 2 ? '#3a2c1e' : '#4a3a26'} strokeWidth={22 - (i % 3) * 5} fill="none" />)}
      <path d="M180 700 Q540 640 900 760 M180 1200 Q540 1300 900 1150" stroke="#3a2c1e" strokeWidth="28" fill="none" />
      <rect width="1080" height="1920" fill={BIRU} opacity={mata ? 0.5 : 0.3} />
      {mata && <g opacity={0.85 + 0.15 * glow * eyes}>
        <ellipse cx="495" cy="900" rx="90" ry="54" fill="#ff2a1a" opacity="0.55" /><ellipse cx="585" cy="900" rx="90" ry="54" fill="#ff2a1a" opacity="0.55" />
        <ellipse cx="495" cy="900" rx="32" ry="18" fill="#ff6a44" /><ellipse cx="585" cy="900" rx="32" ry="18" fill="#ff6a44" />
        <circle cx="495" cy="900" r="5" fill="#200" /><circle cx="585" cy="900" r="5" fill="#200" />
      </g>}
    </>);
  }
  return svg(<rect width="1080" height="1920" fill="#000" />);
};
export default Taman;
