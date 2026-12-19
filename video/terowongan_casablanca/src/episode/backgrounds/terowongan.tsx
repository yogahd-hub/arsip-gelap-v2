import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#0e1210';
const NEON = '#6dffb0', KUNING = '#f2e6a6', BETON = '#3a3e3a', BETON_D = '#262a27', ASPAL = '#1c1f1e';

// Terowongan Casablanca: terowongan jalan raya beton bawah tanah, lampu neon hijau redup berderet di langit-langit,
// cahaya kuning pucat, aspal basah, marka kuning. pose:
// mulut | langit | papan | dinding_marka | atas_motor | siang | balik_tiang | neon | lumut | pov | tiang_trotoar | gelap_hijau
// | sorot | ventilasi | atas_kosong | celah_mata | keluar | helm | helm_pantul

// interior perspektif umum: titik hilang (540, 820)
const Dalam: React.FC<{f: number; light?: number; far?: string; wet?: boolean; trotoar?: boolean; tint?: string}> = ({f, light = 1, far = '#030504', wet, trotoar, tint}) => {
  const lamps = Array.from({length: 9}, (_, i) => {
    const k = Math.pow(i / 9, 1.6);
    const y = 40 + (740 - 40) * k, w = 260 * (1 - k) + 18, cxL = 540 - 230 * (1 - k), cxR = 540 + 230 * (1 - k);
    return {y, w, cxL, cxR, h: 22 * (1 - k) + 4};
  });
  return (
    <g>
      <rect width="1080" height="1920" fill={BETON_D} />
      <path d="M0 0 H1080 L650 745 H430 Z" fill="#2c302d" />
      {[0.15, 0.35, 0.55, 0.75].map((k) => <path key={k} d={`M${430 * k} ${745 * k} Q540 ${745 * k - 120 * (1 - k)} ${1080 - 430 * k} ${745 * k}`} stroke="#1e2220" strokeWidth={14 * (1 - k) + 3} fill="none" />)}
      <path d="M0 0 L430 745 V900 L0 1620 Z" fill={BETON} stroke={INK} strokeWidth="8" />
      <path d="M1080 0 L650 745 V900 L1080 1620 Z" fill={BETON} stroke={INK} strokeWidth="8" />
      {[0.3, 0.55, 0.75, 0.88].map((k) => <g key={k}><line x1={430 * k} y1={745 * k} x2={430 * k} y2={1620 - 720 * k} stroke="#2a2e2b" strokeWidth={10 * (1 - k) + 2} /><line x1={1080 - 430 * k} y1={745 * k} x2={1080 - 430 * k} y2={1620 - 720 * k} stroke="#2a2e2b" strokeWidth={10 * (1 - k) + 2} /></g>)}
      <rect x="430" y="745" width="220" height="155" fill={far} />
      <path d="M0 1620 L430 900 H650 L1080 1620 V1920 H0 Z" fill={ASPAL} stroke={INK} strokeWidth="8" />
      {trotoar && <path d="M1080 1480 L650 890 L650 900 L1080 1620 Z" fill="#4a4e4a" stroke={INK} strokeWidth="6" />}
      <path d="M90 1920 L470 900" stroke={KUNING} strokeWidth="10" opacity="0.6" />
      <path d="M990 1920 L610 900" stroke={KUNING} strokeWidth="10" opacity="0.6" />
      <path d="M540 1920 L540 900" stroke="#d8dcd8" strokeWidth="10" strokeDasharray="90 80" opacity="0.4" />
      {lamps.map((l, i) => (
        <g key={i} opacity={light}>
          <rect x={l.cxL - l.w / 2} y={l.y} width={l.w} height={l.h} rx="4" fill={NEON} opacity="0.75" />
          <rect x={l.cxR - l.w / 2} y={l.y} width={l.w} height={l.h} rx="4" fill={NEON} opacity="0.75" />
          <ellipse cx={l.cxL} cy={l.y + 20} rx={l.w} ry={l.h * 3} fill={NEON} opacity="0.08" />
          <ellipse cx={l.cxR} cy={l.y + 20} rx={l.w} ry={l.h * 3} fill={NEON} opacity="0.08" />
        </g>
      ))}
      {wet && Array.from({length: 7}, (_, i) => <rect key={i} x={440 + i * 30 - 6} y={1000 + i * 120 + ((f * 2) % 40)} width={12} height={80 + i * 30} fill={NEON} opacity="0.12" />)}
      <ellipse cx="540" cy="1300" rx="520" ry="300" fill={NEON} opacity={0.05 * light} />
      {tint && <rect width="1080" height="1920" fill={tint} opacity="0.25" />}
    </g>
  );
};
const Tiang: React.FC<{x: number; w: number}> = ({x, w}) => (
  <g>
    <rect x={x} y="-20" width={w} height="1960" fill="#454a46" stroke={INK} strokeWidth="10" />
    <rect x={x + w * 0.65} y="-20" width={w * 0.35} height="1960" fill="#2c302d" />
    {[300, 900, 1500].map((y) => <rect key={y} x={x} y={y} width={w} height="70" fill={KUNING} opacity="0.5" />)}
    {[300, 900, 1500].map((y) => <rect key={'b' + y} x={x} y={y + 35} width={w} height="35" fill="#1a1a1a" opacity="0.6" />)}
  </g>
);

const Terowongan: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const m = pose ?? 'mulut';
  const T = f / Math.max(1, D);
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920">{c}</svg>;

  if (m === 'mulut') return svg(<>
    <rect width="1080" height="1920" fill="#06080a" />
    <rect width="1080" height="600" fill="#0c1018" />
    {[[60, 380, 120, 260], [220, 300, 160, 340], [800, 340, 140, 300], [940, 260, 120, 380]].map(([x, y, w, h], i) => <g key={i}><rect x={x} y={y} width={w} height={h} fill="#101418" />{Array.from({length: 6}, (_, j) => <rect key={j} x={x + 20 + (j % 2) * 50} y={y + 30 + Math.floor(j / 2) * 70} width="24" height="30" fill={KUNING} opacity={(i + j) % 3 ? 0.15 : 0.45} />)}</g>)}
    {/* fasad beton portal */}
    <rect x="0" y="560" width="1080" height="260" fill="#4a4e4a" stroke={INK} strokeWidth="10" />
    <rect x="0" y="560" width="1080" height="40" fill="#5a5e5a" />
    <path d="M60 1500 V900 Q60 820 140 820 H940 Q1020 820 1020 900 V1500 Z" fill="#4a4e4a" stroke={INK} strokeWidth="10" />
    {/* lubang terowongan */}
    <path d="M140 1500 V960 Q140 880 220 880 H860 Q940 880 940 960 V1500 Z" fill="#020303" />
    <g transform="translate(140 880) scale(0.74 0.32)"><Dalam f={f} far="#000" /></g>
    <rect x="140" y="1300" width="800" height="200" fill="#020303" opacity="0.6" />
    <path d="M0 1500 H1080 V1920 H0 Z" fill={ASPAL} stroke={INK} strokeWidth="8" />
    <path d="M540 1520 V1920" stroke="#d8dcd8" strokeWidth="12" strokeDasharray="90 80" opacity="0.4" />
    <path d="M200 1920 L320 1500 M880 1920 L760 1500" stroke={KUNING} strokeWidth="10" opacity="0.5" />
    <ellipse cx="540" cy="1460" rx="420" ry="60" fill={NEON} opacity="0.12" />
  </>);

  if (m === 'langit') {
    const sh = Math.sin(f / 30) * 0.03;
    return svg(<>
      <rect width="1080" height="1920" fill="#1c201d" />
      {/* lengkung langit-langit dilihat dari bawah, menjauh ke atas */}
      {Array.from({length: 11}, (_, i) => {
        const k = Math.pow(i / 10, 1.5);
        const y = 1920 - 1600 * k, rx = 900 * (1 - k) + 60;
        return <path key={i} d={`M${540 - rx} ${y + 200 * (1 - k)} Q540 ${y - 260 * (1 - k)} ${540 + rx} ${y + 200 * (1 - k)}`} stroke="#2e332f" strokeWidth={30 * (1 - k) + 3} fill="none" />;
      })}
      {Array.from({length: 10}, (_, i) => {
        const k = Math.pow(i / 10, 1.5);
        const y = 1880 - 1600 * k, w = 40 * (1 - k) + 6, h = 200 * (1 - k) + 14;
        return <g key={i}><rect x={540 - 250 * (1 - k) - w / 2} y={y - h} width={w} height={h} rx="4" fill={NEON} opacity={0.7 + sh} /><rect x={540 + 250 * (1 - k) - w / 2} y={y - h} width={w} height={h} rx="4" fill={NEON} opacity={0.7 + sh} /></g>;
      })}
      {[[300, 1300], [760, 900], [480, 600], [650, 1600]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="110" ry="50" fill="#2a3a2a" opacity="0.7" />)}
      {[[380, 1100], [700, 1400]].map(([x, y], i) => <circle key={i} cx={x} cy={y + ((f * 3) % 200)} r="7" fill="#b8d8c8" opacity="0.6" />)}
      <rect width="1080" height="1920" fill="#000" opacity="0.2" />
    </>);
  }

  if (m === 'papan') return svg(<>
    <rect width="1080" height="1920" fill="#080a0a" />
    <rect x="0" y="1100" width="1080" height="820" fill="#3e423e" stroke={INK} strokeWidth="10" />
    <path d="M140 1920 V1500 Q140 1400 240 1400 H840 Q940 1400 940 1500 V1920 Z" fill="#020303" />
    <rect x="160" y="1080" width="30" height="80" fill="#5a5a5a" /><rect x="890" y="1080" width="30" height="80" fill="#5a5a5a" />
    {/* papan hijau tua */}
    <rect x="110" y="560" width="860" height="520" rx="16" fill="#1e5a38" stroke={INK} strokeWidth="14" />
    <rect x="140" y="590" width="800" height="460" rx="10" fill="none" stroke="#e8e8d8" strokeWidth="8" />
    <text x="540" y="740" textAnchor="middle" fontFamily="Arial, sans-serif" fontWeight="900" fontSize="90" fill="#ecebdc">TEROWONGAN</text>
    <text x="540" y="860" textAnchor="middle" fontFamily="Arial, sans-serif" fontWeight="900" fontSize="96" fill="#ecebdc">CASABLANCA</text>
    <path d="M540 900 V1010 M490 950 L540 900 L590 950" stroke="#ecebdc" strokeWidth="18" fill="none" strokeLinecap="round" strokeLinejoin="round" />
    {/* debu & karat */}
    {Array.from({length: 40}, (_, i) => <circle key={i} cx={130 + ((i * 173) % 820)} cy={580 + ((i * 97) % 480)} r={4 + (i % 5) * 3} fill="#6a6a50" opacity="0.35" />)}
    <path d="M110 1060 Q300 1000 520 1060 Q760 1010 970 1060 V1080 H110 Z" fill="#5a4a30" opacity="0.6" />
    <rect width="1080" height="1920" fill={NEON} opacity="0.05" />
    <rect width="1080" height="1920" fill="#000" opacity="0.25" />
  </>);

  if (m === 'dinding_marka') return svg(<>
    <rect width="1080" height="1920" fill={BETON} />
    {Array.from({length: 7}, (_, i) => <line key={i} x1={i * 180} y1="0" x2={i * 180} y2="1300" stroke="#2a2e2b" strokeWidth="8" />)}
    <rect x="0" y="380" width="1080" height="60" fill={KUNING} opacity="0.35" />
    <rect x="0" y="440" width="1080" height="20" fill="#202422" />
    {[[200, 700], [700, 900], [450, 1100]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="140" ry="40" fill="#2e322f" opacity="0.8" />)}
    <rect x="0" y="1260" width="1080" height="60" fill="#4a4e4a" stroke={INK} strokeWidth="8" />
    <rect x="0" y="1320" width="1080" height="600" fill={ASPAL} />
    <rect x="0" y="1420" width="1080" height="24" fill={KUNING} opacity="0.85" />
    <rect x="0" y="1700" width="1080" height="16" fill="#d8dcd8" opacity="0.3" />
    <ellipse cx="540" cy="200" rx="600" ry="160" fill={NEON} opacity="0.12" />
    <rect width="1080" height="1920" fill="#000" opacity="0.15" />
  </>);

  if (m === 'atas_motor' || m === 'atas_kosong') {
    const y = 1700 - f * 4;
    return svg(<>
      <rect width="1080" height="1920" fill={ASPAL} />
      <rect x="0" y="0" width="120" height="1920" fill="#3e423e" /><rect x="960" y="0" width="120" height="1920" fill="#3e423e" />
      <rect x="120" y="0" width="16" height="1920" fill={KUNING} opacity="0.7" /><rect x="944" y="0" width="16" height="1920" fill={KUNING} opacity="0.7" />
      {Array.from({length: 12}, (_, i) => <rect key={i} x="532" y={i * 170 - ((f * 4) % 170) * (m === 'atas_motor' ? 0 : 0)} width="16" height="90" fill="#d8dcd8" opacity="0.45" />)}
      {[300, 900, 1500].map((yy) => <g key={yy}><ellipse cx="330" cy={yy} rx="200" ry="120" fill={NEON} opacity="0.12" /><ellipse cx="750" cy={yy} rx="200" ry="120" fill={NEON} opacity="0.12" /></g>)}
      {[200, 800, 1400].map((yy) => <g key={yy}><circle cx="400" cy={yy + 60} r="16" fill="#d8d8b8" opacity={0.15 + 0.1 * Math.sin(f / 9 + yy)} /><ellipse cx="400" cy={yy} rx="20" ry="9" fill="#d8d8b8" opacity={0.15 + 0.1 * Math.sin(f / 9 + yy)} /></g>)}
      {m === 'atas_motor' && <g transform={`translate(400 ${y}) scale(1.6)`}>
        <path d="M-30 -260 L30 -260 L60 -500 L-60 -500 Z" fill={KUNING} opacity="0.25" />
        <rect x="-18" y="-120" width="36" height="240" rx="16" fill="#202020" stroke={INK} strokeWidth="6" />
        <rect x="-60" y="-80" width="120" height="16" rx="8" fill="#555" />
        <ellipse cx="0" cy="-20" rx="44" ry="60" fill="#3a5a8a" stroke={INK} strokeWidth="6" />
        <circle cx="0" cy="-50" r="30" fill="#c23a2a" stroke={INK} strokeWidth="6" />
        <rect x="-10" y="110" width="20" height="16" fill="#ff3a2a" />
      </g>}
      <rect width="1080" height="1920" fill="#000" opacity="0.2" />
    </>);
  }

  if (m === 'siang') {
    const dim = Math.min(1, T * 1.5);
    return svg(<>
      <Dalam f={f} far={`rgb(${Math.round(230 - 200 * dim)},${Math.round(224 - 194 * dim)},${Math.round(180 - 160 * dim)})`} />
      {[[300, 1350, 1], [700, 1250, 0.8], [470, 1080, 0.5], [600, 960, 0.3], [380, 1000, 0.35]].map(([x, y, s], i) => (
        <g key={i} transform={`translate(${x} ${y + Math.sin(f / 10 + i) * 3}) scale(${s})`} opacity={1 - dim * 0.9}>
          <rect x="-150" y="-170" width="300" height="170" rx="24" fill={['#b23a2a', '#e8e8e8', '#2a4a8a', '#3a3a3a', '#d8b040'][i]} stroke={INK} strokeWidth="9" />
          <rect x="-110" y="-150" width="220" height="60" rx="10" fill="#1a2028" />
          <rect x="-140" y="-60" width="40" height="20" fill="#ff2a2a" /><rect x="100" y="-60" width="40" height="20" fill="#ff2a2a" />
          <rect x="-150" y="0" width="60" height="30" fill="#111" /><rect x="90" y="0" width="60" height="30" fill="#111" />
        </g>
      ))}
      <rect width="1080" height="1920" fill="#fff6d0" opacity={0.18 * (1 - dim)} />
      <rect width="1080" height="1920" fill="#000" opacity={0.35 * dim} />
    </>);
  }

  if (m === 'balik_tiang' || m === 'tiang_trotoar' || m === 'helm') return svg(<>
    <Dalam f={f} trotoar />
    {(m === 'tiang_trotoar' || m === 'helm') && <path d="M1080 1300 L650 860 V900 L1080 1500 Z" fill="#5a5e5a" stroke={INK} strokeWidth="8" />}
    {m === 'helm' && <g transform="translate(780 1300) rotate(-20)">
      <ellipse cx="0" cy="40" rx="130" ry="26" fill="#000" opacity="0.5" />
      <path d="M-110 30 Q-120 -110 0 -120 Q120 -110 110 30 Z" fill="#1a1a1e" stroke={INK} strokeWidth="9" />
      <path d="M-90 -10 Q-80 -70 20 -76 Q90 -70 100 -10 Q40 6 -90 -10 Z" fill="#3a5a50" stroke={INK} strokeWidth="6" />
      <path d="M-60 -50 Q-20 -64 30 -60" stroke="#b8f0d0" strokeWidth="6" fill="none" opacity="0.7" />
      <path d="M-110 30 H110" stroke="#e8e8e8" strokeWidth="8" />
    </g>}
    <Tiang x={m === 'balik_tiang' ? -60 : -80} w={m === 'balik_tiang' ? 300 : 260} />
    {m === 'balik_tiang' && <rect x="240" y="1400" width="840" height="60" fill="#3a3e3a" opacity="0.8" />}
  </>);

  if (m === 'neon') {
    const off = Math.abs(T - 0.45) < 0.04 ? 0.08 : 1;
    return svg(<>
      <rect width="1080" height="1920" fill="#1a1e1b" />
      {Array.from({length: 9}, (_, i) => <line key={i} x1="0" y1={i * 240} x2="1080" y2={i * 240 - 60} stroke="#141816" strokeWidth="12" />)}
      <rect x="120" y="760" width="840" height="140" rx="20" fill="#2c302d" stroke={INK} strokeWidth="10" />
      <rect x="150" y="790" width="780" height="80" rx="40" fill={off > 0.5 ? NEON : '#2a3a30'} opacity={0.9 * off + 0.1} />
      <ellipse cx="540" cy="830" rx="600" ry="300" fill={NEON} opacity={0.15 * off} />
      {[0, 1, 2, 3].map((i) => <rect key={i} x={180 + i * 220} y="760" width="10" height="140" fill="#1a1e1b" />)}
      <rect width="1080" height="1920" fill="#000" opacity={off > 0.5 ? 0.1 : 0.55} />
    </>);
  }

  if (m === 'lumut') return svg(<>
    <rect width="1080" height="1920" fill="#343834" />
    {Array.from({length: 8}, (_, i) => <line key={i} x1="0" y1={i * 260} x2="1080" y2={i * 260} stroke="#262a27" strokeWidth="10" />)}
    {[[180, 500, 240], [760, 900, 280], [350, 1250, 220], [900, 400, 160], [100, 1500, 180]].map(([x, y, r], i) => <ellipse key={i} cx={x} cy={y} rx={r} ry={r * 0.5} fill="#3a6a32" opacity="0.7" />)}
    {[[180, 500], [760, 900], [350, 1250]].map(([x, y], i) => <ellipse key={'h' + i} cx={x - 30} cy={y - 20} rx="60" ry="22" fill={NEON} opacity="0.2" />)}
    {[260, 520, 820].map((x, i) => <path key={x} d={`M${x} 0 Q${x + 12} 600 ${x - 8} 1300`} stroke="#222622" strokeWidth="26" opacity="0.6" />)}
    {[260, 520, 820].map((x, i) => <ellipse key={'d' + x} cx={x} cy={200 + ((f * 4 + i * 150) % 1100)} rx="8" ry="12" fill="#c8e8d8" opacity="0.7" />)}
    <rect x="0" y="1550" width="1080" height="370" fill={ASPAL} />
    <rect x="0" y="1550" width="1080" height="30" fill="#4a4e4a" />
    <rect width="1080" height="1920" fill={NEON} opacity="0.04" />
  </>);

  if (m === 'pov') return svg(<>
    <Dalam f={f} wet far="#000" light={0.85} />
    {/* pantulan basah di aspal */}
    {Array.from({length: 6}, (_, i) => <rect key={i} x={380 + i * 60} y={1100 + i * 110} width={14} height={160} fill={NEON} opacity="0.18" />)}
    <ellipse cx="760" cy="880" rx="120" ry="120" fill="#000" opacity="0.7" />
    <rect width="1080" height="1920" fill="#000" opacity="0.15" />
  </>);

  if (m === 'gelap_hijau') return svg(<>
    <rect width="1080" height="1920" fill="#040806" />
    <ellipse cx="540" cy="200" rx="700" ry="300" fill={NEON} opacity="0.1" />
    <rect x="0" y="0" width="1080" height="40" fill={NEON} opacity="0.3" />
  </>);

  if (m === 'sorot') {
    const sx = -200 + ((f % 120) / 120) * 1500;
    return svg(<>
      <Dalam f={f} light={0.6} />
      <defs><radialGradient id="tw-beam" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#fff6d8" stopOpacity="0.55" /><stop offset="1" stopColor="#fff6d8" stopOpacity="0" /></radialGradient></defs>
      <ellipse cx={sx} cy="900" rx="380" ry="600" fill="url(#tw-beam)" />
      {[0.35, 0.6, 0.8].map((k, i) => <path key={i} d={`M${430 * k} ${1620 - 720 * k} L${430 * k + (sx - 540) * 0.6} ${1620 - 720 * k - 600 * (1 - k)}`} stroke="#000" strokeWidth={30 * (1 - k) + 8} opacity="0.55" />)}
    </>);
  }

  if (m === 'ventilasi' || m === 'celah_mata') {
    const rot = f * 1.5;
    const glow = 0.6 + 0.4 * Math.sin(f / 7);
    const eyes = m === 'celah_mata' ? Math.min(1, T * 2.5) : 0;
    return svg(<>
      <rect width="1080" height="1920" fill={BETON} />
      {Array.from({length: 8}, (_, i) => <line key={i} x1={i * 160} y1="0" x2={i * 160} y2="1920" stroke="#2c302d" strokeWidth="8" />)}
      {m === 'ventilasi' ? <g>
        <circle cx="540" cy="860" r="380" fill="#1a1e1c" stroke={INK} strokeWidth="14" />
        <g transform={`rotate(${rot} 540 860)`}>{[0, 72, 144, 216, 288].map((a) => <path key={a} transform={`rotate(${a} 540 860)`} d="M540 860 Q620 640 560 500 Q480 620 540 860 Z" fill="#4a504c" stroke={INK} strokeWidth="6" />)}</g>
        <circle cx="540" cy="860" r="50" fill="#5a605c" stroke={INK} strokeWidth="8" />
        {Array.from({length: 9}, (_, i) => <line key={i} x1={160 + i * 95} y1="480" x2={160 + i * 95} y2="1240" stroke="#5a605c" strokeWidth="8" opacity="0.8" />)}
        <circle cx="540" cy="860" r="380" fill="none" stroke="#5a605c" strokeWidth="24" />
      </g> : <g>
        <rect x="100" y="560" width="880" height="620" rx="14" fill="#050806" stroke={INK} strokeWidth="14" />
        {Array.from({length: 7}, (_, i) => <rect key={i} x="100" y={600 + i * 84} width="880" height="40" fill="#4a504c" stroke={INK} strokeWidth="5" />)}
        <g opacity={eyes * glow}>
          <ellipse cx="430" cy="770" rx="60" ry="16" fill="#ff2a1a" opacity="0.5" /><ellipse cx="650" cy="770" rx="60" ry="16" fill="#ff2a1a" opacity="0.5" />
          <ellipse cx="430" cy="770" rx="22" ry="9" fill="#ff4a2a" /><ellipse cx="650" cy="770" rx="22" ry="9" fill="#ff4a2a" />
        </g>
      </g>}
      <ellipse cx="540" cy="200" rx="600" ry="200" fill={NEON} opacity="0.12" />
      <rect width="1080" height="1920" fill="#000" opacity="0.2" />
    </>);
  }

  if (m === 'keluar') return svg(<>
    <Dalam f={f} far="#28324a" light={0.8} />
    {/* kota malam di ujung terowongan */}
    {[[440, 800, 40, 100], [490, 780, 30, 120], [530, 820, 40, 80], [580, 770, 36, 130], [620, 810, 28, 90]].map(([x, y, w, h], i) => <g key={i}><rect x={x} y={y} width={w} height={h} fill="#0c1220" />{[0, 1, 2].map((j) => <rect key={j} x={x + 8} y={y + 10 + j * 28} width="8" height="10" fill={KUNING} opacity="0.6" />)}</g>)}
    <rect x="430" y="745" width="220" height="155" fill="#c8d0e0" opacity={0.25 + 0.05 * Math.sin(f / 20)} />
    <ellipse cx="540" cy="830" rx="300" ry="160" fill="#c8d0e0" opacity="0.15" />
  </>);

  if (m === 'helm_pantul') {
    const up = Math.min(1, T * 2);
    return svg(<>
      <rect width="1080" height="1920" fill="#050706" />
      {/* helm sangat dekat: kaca visor besar melengkung */}
      <path d="M-40 1920 V700 Q-20 200 540 160 Q1100 200 1120 700 V1920 Z" fill="#141618" stroke={INK} strokeWidth="14" />
      <path d="M40 1400 Q60 600 540 560 Q1020 600 1040 1400 Q540 1480 40 1400 Z" fill="#0e1a16" stroke={INK} strokeWidth="12" />
      <clipPath id="tw-visor"><path d="M40 1400 Q60 600 540 560 Q1020 600 1040 1400 Q540 1480 40 1400 Z" /></clipPath>
      <g clipPath="url(#tw-visor)">
        {/* pantulan terowongan melengkung */}
        <path d="M40 700 Q540 900 1040 700" stroke={NEON} strokeWidth="16" opacity="0.35" fill="none" />
        <path d="M40 820 Q540 1000 1040 820" stroke={NEON} strokeWidth="10" opacity="0.25" fill="none" />
        {/* ujung kain kafan berdiri di belakang */}
        <g opacity={0.25 + 0.6 * up} transform="translate(620 0)">
          <path d="M-110 1480 Q-130 1100 -90 820 Q0 760 90 820 Q130 1100 110 1480 Z" fill="#d8d2be" opacity="0.9" />
          <path d="M-60 900 Q-70 1200 -50 1460 M50 880 Q60 1200 40 1460" stroke="#a09884" strokeWidth="12" fill="none" />
          <rect x="-110" y="1300" width="220" height="30" rx="12" fill="#a09884" />
        </g>
      </g>
      <path d="M120 900 Q300 640 600 620" stroke="#e8fff0" strokeWidth="14" opacity="0.25" fill="none" strokeLinecap="round" />
    </>);
  }
  return svg(<rect width="1080" height="1920" fill="#000" />);
};
export default Terowongan;
