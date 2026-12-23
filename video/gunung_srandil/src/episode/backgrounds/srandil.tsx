import React from 'react';
import type {AssetProps} from '../../engine/types';

// Gunung Srandil (Adipala, Cilacap) malam — dari "Ciri Geometri Utama": bukit karang rendah di tepi laut selatan dipenuhi beringin besar rimbun,
// jalur setapak batu lembap berlumut naik ke petilasan kayu & beton kecil, pagar besi tua berbatasan langsung dengan deburan ombak malam.
// Warna khas: hijau gelap lumut karang + oranye redup bara kemenyan. SEMUA pose bergerak (ombak, akar gantung, kabut, api, asap).
const INK = '#040504';
const KARANG = '#262a24', KARANG_D = '#141712', KARANG_L = '#3e4638', LUMUT = '#2e4a2a', LUMUT_L = '#4a6e3a', BATU = '#45483e', BATU_D = '#2a2c26',
  DAUN = '#0e1a10', DAUN_L = '#1c3220', KAYU = '#4a3020', KAYU_L = '#6e4a30', ORANYE = '#e8823a', BARA = '#ff7a2a', ASAP = '#eceee6', LAUT = '#0c1a26', LANGIT = '#0a1424', BUIH = '#cfdce4', BETON = '#6a6a62';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const md = (a: number, b: number) => ((a % b) + b) % b;

const Defs = () => <defs>
  <filter id="sr-bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="24" /></filter>
  <filter id="sr-bl2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8" /></filter>
  <pattern id="sr-lumut" width="60" height="60" patternUnits="userSpaceOnUse"><rect width="60" height="60" fill={KARANG} /><circle cx="14" cy="18" r="10" fill={LUMUT} /><circle cx="44" cy="40" r="13" fill={LUMUT} opacity="0.8" /><circle cx="38" cy="10" r="5" fill={LUMUT_L} opacity="0.6" /></pattern>
</defs>;
const Asap: React.FC<{x: number; y: number; f: number; h?: number; o?: number; w?: number}> = ({x, y, f, h = 500, o = 0.5, w = 1}) => <g filter="url(#sr-bl2)">
  {Array.from({length: 6}, (_, i) => { const p = md(f / 60 + i / 6, 1); return <ellipse key={i} cx={x + Math.sin(f / 18 + i * 1.3) * 40 * w * (0.3 + p)} cy={y - p * h} rx={(14 + p * 80) * w} ry={(10 + p * 44) * w} fill={ASAP} opacity={o * (1 - p)} />; })}
</g>;
const Kabut: React.FC<{y: number; f: number; o?: number}> = ({y, f, o = 0.25}) => <g opacity={o} filter="url(#sr-bl)">
  <ellipse cx={md(f * 1.4, 1700) - 300} cy={y} rx="560" ry="90" fill="#9fb0b4" />
  <ellipse cx={md(f * 0.9 + 800, 1700) - 300} cy={y + 120} rx="480" ry="70" fill="#9fb0b4" />
</g>;
const Langit: React.FC<{f: number; h?: number; bulan?: boolean}> = ({f, h = 1920, bulan}) => <g>
  <rect width="1080" height={h} fill={LANGIT} />
  {Array.from({length: 26}, (_, i) => <circle key={i} cx={(i * 197) % 1080} cy={(i * 131) % 700} r={1.5 + (i % 3)} fill="#e8f0ff" opacity={0.2 + 0.5 * Math.abs(Math.sin(f / 15 + i))} />)}
  {bulan && <g><circle cx="800" cy="300" r="180" fill="#dfe6e8" opacity="0.08" /><circle cx="800" cy="300" r="90" fill="#e6ece8" /><circle cx="770" cy="280" r="16" fill="#c8d0cc" /><circle cx="830" cy="330" r="10" fill="#c8d0cc" /></g>}
  {[0, 1].map((i) => <ellipse key={'aw' + i} cx={md(f * 0.6 + i * 600, 1500) - 200} cy={200 + i * 180} rx="260" ry="34" fill="#1a2434" opacity="0.7" />)}
</g>;
// laut: garis ombak bergerak + buih; beku = buih berhenti
const Laut: React.FC<{y: number; f: number; h?: number; beku?: number}> = ({y, f, h = 600, beku = 0}) => { const ff = f * (1 - beku); return <g>
  <rect x="0" y={y} width="1080" height={h} fill={LAUT} />
  {Array.from({length: 9}, (_, i) => { const yy = y + 30 + i * (h / 9); const sh = Math.sin(ff / 12 + i) * 30; return <path key={i} d={`M-40 ${yy} Q270 ${yy - 14 + sh * 0.2} 540 ${yy} T1120 ${yy}`} stroke={i % 2 ? '#1e3446' : '#2a4458'} strokeWidth={6 + i} fill="none" transform={`translate(${md(ff * (2 + i * 0.4), 300) - 150} 0)`} />; })}
  {Array.from({length: 14}, (_, i) => { const p = md(ff / 40 + i / 14, 1); return <ellipse key={'b' + i} cx={(i * 173) % 1080} cy={y + h - 40 - p * h * 0.6} rx={40 + (i % 4) * 16} ry="8" fill={BUIH} opacity={0.35 * (1 - p)} />; })}
</g>; };
// beringin besar: batang lebar, tajuk, akar gantung bergoyang
const Beringin: React.FC<{x: number; y: number; s: number; f: number; akar?: number}> = ({x, y, s, f, akar = 10}) => <g transform={`translate(${x} ${y}) scale(${s})`}>
  <path d="M-110 0 Q-70 -300 -60 -560 Q-180 -620 -300 -600 L-60 -640 Q0 -700 60 -640 L300 -620 Q180 -600 60 -560 Q70 -300 110 0 Z" fill="#1e1610" stroke={INK} strokeWidth="6" />
  {[-80, -30, 20, 70].map((ax) => <path key={ax} d={`M${ax} -40 Q${ax * 1.4} -10 ${ax * 2} 0`} stroke="#1e1610" strokeWidth="24" fill="none" />)}
  <g transform={`rotate(${Math.sin(f / 26 + x) * 1.2} 0 -700)`}>
    {Array.from({length: 11}, (_, i) => <circle key={i} cx={Math.cos(i * 0.62) * 330} cy={-760 + Math.sin(i * 1.7) * 110 - Math.abs(Math.cos(i * 0.62)) * -60} r={190 - (i % 3) * 30} fill={i % 2 ? DAUN : DAUN_L} />)}
  </g>
  {Array.from({length: akar}, (_, i) => { const ax = -300 + i * (600 / Math.max(1, akar - 1)); return <path key={'g' + i} d={`M${ax} -620 q${Math.sin(f / 16 + i) * 16} 220 ${Math.sin(f / 13 + i) * 26} ${300 + (i % 3) * 120}`} stroke="#3a2e22" strokeWidth="6" fill="none" />; })}
</g>;
const Bohlam: React.FC<{x: number; y: number; f: number; s?: number; on?: number}> = ({x, y, f, s = 1, on = 1}) => { const a = Math.sin(f / 9 + x * 0.01) * 14; const bx = x + Math.sin(a * Math.PI / 180) * 70 * s, by = y + 70 * s; const fl = on * (0.8 + 0.2 * Math.sin(f * 1.7)); return <g>
  <path d={`M${x} ${y} L${bx} ${by}`} stroke="#141414" strokeWidth={3 * s} />
  <ellipse cx={bx} cy={by + 14 * s} rx={11 * s} ry={14 * s} fill="#ffd2a0" />
  <circle cx={bx} cy={by + 14 * s} r={80 * s} fill={ORANYE} opacity={0.2 * fl} /><circle cx={bx} cy={by + 14 * s} r={220 * s} fill={ORANYE} opacity={0.07 * fl} />
</g>; };
const Mangkuk: React.FC<{x: number; y: number; s: number; f: number; nyala?: number}> = ({x, y, s, f, nyala = 1}) => <g transform={`translate(${x} ${y}) scale(${s})`}>
  <circle cx="0" cy="-30" r="200" fill={BARA} opacity={0.14 * nyala} />
  <path d="M-150 -40 Q-130 60 0 70 Q130 60 150 -40 Z" fill="#7a4a2e" stroke={INK} strokeWidth="6" />
  <ellipse cx="0" cy="-40" rx="150" ry="30" fill="#5a3420" stroke={INK} strokeWidth="5" />
  {Array.from({length: 9}, (_, i) => <ellipse key={i} cx={-100 + i * 25} cy={-44 + (i % 2) * 6} rx="16" ry="9" fill={nyala > 0.1 ? BARA : '#3a3a36'} opacity={nyala > 0.1 ? nyala * (0.6 + 0.4 * Math.sin(f / 4 + i)) : 0.9} />)}
</g>;
// petilasan kecil (beton + kayu) dengan kain putih kusam menutup pintu
const Petilasan: React.FC<{x: number; y: number; s: number; f: number; lilin?: boolean}> = ({x, y, s, f, lilin}) => <g transform={`translate(${x} ${y}) scale(${s})`}>
  <path d="M-260 -380 L0 -520 L260 -380 Z" fill={KAYU} stroke={INK} strokeWidth="6" />
  <rect x="-220" y="-380" width="440" height="380" fill={BETON} stroke={INK} strokeWidth="6" />
  <rect x="-220" y="-380" width="440" height="380" fill="url(#sr-lumut)" opacity="0.35" />
  <rect x="-90" y="-300" width="180" height="300" fill="#140e08" stroke={KAYU_L} strokeWidth="10" />
  <path d={`M-84 -294 H84 V${-80 + Math.sin(f / 10) * 8} Q0 ${-50 + Math.sin(f / 8) * 12} -84 ${-90 + Math.sin(f / 9) * 8} Z`} fill="#cfcabc" opacity="0.85" />
  {lilin && [-150, 150].map((lx) => <g key={lx}><rect x={lx - 8} y="-60" width="16" height="50" fill="#e8e0c8" /><ellipse cx={lx} cy={-74 + Math.sin(f / 3 + lx) * 2} rx="7" ry={13 + Math.sin(f / 2 + lx) * 3} fill="#ffb060" /><circle cx={lx} cy="-70" r="70" fill={ORANYE} opacity={0.18 + 0.05 * Math.sin(f / 3)} /></g>)}
</g>;
const Daun: React.FC<{f: number; n?: number; y0?: number}> = ({f, n = 8, y0 = 0}) => <g>{Array.from({length: n}, (_, i) => { const p = md(f / 90 + i / n, 1); return <ellipse key={i} cx={(i * 151 + Math.sin(f / 20 + i) * 60) % 1080} cy={y0 + p * 1920} rx="16" ry="7" fill={['#6a4a24', '#8a6a34', '#4a5a2a'][i % 3]} transform={`rotate(${f * 3 + i * 40} ${(i * 151) % 1080} ${y0 + p * 1920})`} />; })}</g>;
const Karang: React.FC<{d: string}> = ({d}) => <g><path d={d} fill="url(#sr-lumut)" stroke={INK} strokeWidth="7" /><path d={d} fill="#000" opacity="0.25" /></g>;
const Setapak: React.FC<{f: number; top?: number}> = ({f, top = 900}) => <g>
  <path d={`M380 ${top} L700 ${top} L1080 1920 L0 1920 Z`} fill={BATU} />
  {Array.from({length: 10}, (_, i) => { const p = i / 10; const yy = top + Math.pow(p, 1.6) * (1920 - top); const w = 160 + p * 380; return <g key={i}><path d={`M${540 - w} ${yy} H${540 + w}`} stroke={BATU_D} strokeWidth={4 + p * 10} /><ellipse cx={540 + Math.sin(i * 2.3) * w * 0.5} cy={yy + 10 + p * 20} rx={20 + p * 50} ry={6 + p * 12} fill={LUMUT} opacity="0.7" /></g>; })}
  {Array.from({length: 6}, (_, i) => <ellipse key={'k' + i} cx={300 + i * 100} cy={1500 + (i % 2) * 120} rx="30" ry="8" fill="#9ab0b8" opacity={0.2 + 0.15 * Math.sin(f / 6 + i)} />)}
</g>;

const Srandil: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const m = pose ?? 'bukit_wide';
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920"><Defs />{c}</svg>;

  if (m === 'bukit_wide') return svg(<>
    <Langit f={f} bulan />
    <path d="M-40 1100 Q140 760 360 700 Q560 640 760 740 Q920 820 1120 1120 Z" fill={KARANG_D} />
    <Beringin x={300} y={980} s={0.55} f={f} akar={6} /><Beringin x={720} y={960} s={0.6} f={f + 30} akar={6} /><Beringin x={520} y={900} s={0.42} f={f + 60} akar={5} />
    <circle cx="560" cy="860" r="8" fill={ORANYE} opacity={0.6 + 0.3 * Math.sin(f / 5)} /><circle cx="440" cy="900" r="6" fill={ORANYE} opacity={0.5 + 0.3 * Math.sin(f / 4)} />
    <Asap x={560} y={850} f={f} h={260} o={0.25} w={0.5} />
    <Laut y={1100} f={f} h={820} />
    {[0, 1, 2].map((i) => { const p = md(f / 45 + i / 3, 1); return <path key={i} d={`M${-50 + i * 380} ${1130 + p * 40} q120 ${-60 * (1 - p)} 260 0`} stroke={BUIH} strokeWidth={14 * (1 - p)} fill="none" opacity={0.7 * (1 - p)} />; })}
    <Kabut y={1050} f={f} o={0.25} />
  </>);

  if (m === 'gerbang') return svg(<>
    <Langit f={f} h={1200} />
    <Beringin x={540} y={1300} s={1.3} f={f} akar={12} />
    <rect x="0" y="1200" width="1080" height="720" fill={BATU_D} />
    <Setapak f={f} top={1150} />
    <rect x="150" y="620" width="150" height="700" fill="url(#sr-lumut)" stroke={INK} strokeWidth="7" /><rect x="780" y="620" width="150" height="700" fill="url(#sr-lumut)" stroke={INK} strokeWidth="7" />
    <path d="M110 640 L540 520 L970 640 L970 700 L110 700 Z" fill="url(#sr-lumut)" stroke={INK} strokeWidth="7" />
    {[130, 800].map((x) => <rect key={x} x={x} y="590" width="150" height="40" fill={BATU} stroke={INK} strokeWidth="5" />)}
    <Bohlam x={540} y={700} f={f} s={1.3} />
    <Daun f={f} n={6} />
    <Kabut y={1500} f={f} o={0.3} />
  </>);

  if (m === 'tangga_basah' || m === 'tangga_turun') {
    const turun = m === 'tangga_turun'; const ph = f / (turun ? 3.2 : 6);
    return svg(<>
      <rect width="1080" height="1920" fill="#0a0e0c" />
      {Array.from({length: 7}, (_, i) => { const y = 200 + i * 260 + (turun ? md(f * 6, 260) : 0); return <g key={i}><rect x="0" y={y} width="1080" height="200" fill={i % 2 ? BATU : '#3e4038'} stroke={INK} strokeWidth="6" /><rect x="0" y={y} width="1080" height="200" fill="url(#sr-lumut)" opacity="0.4" /><rect x="0" y={y} width="1080" height="18" fill="#7a8a88" opacity="0.4" /><path d={`M80 ${y + 40} q200 30 380 0 q240 -30 520 10`} stroke="#9ab0b8" strokeWidth="4" fill="none" opacity={0.25 + 0.2 * Math.sin(f / 7 + i)} /></g>; })}
      {!turun && Array.from({length: 16}, (_, i) => { const p = md(f / 14 + i / 16, 1); return <circle key={i} cx={(i * 211) % 1080} cy={400 + p * 900} r={4 + (i % 3) * 2} fill={BUIH} opacity={0.6 * (1 - p)} />; })}
      <Daun f={f} n={7} />
      {/* kaki bersepatu (orang ketiga, close-up): jins + sepatu */}
      {(turun ? [0, 1] : [0]).map((k) => { const sw = Math.sin(ph + k * Math.PI); const x = turun ? 360 + k * 320 + sw * 40 : 560; const lift = Math.max(0, sw) * (turun ? 120 : 80); const y = (turun ? 1150 : 1250) + (turun ? -lift : -lift + ease(T) * 60); return <g key={k}>
        <path d={`M${x - 60} -20 L${x - 70} ${y - 200} L${x + 70} ${y - 200} L${x + 60} -20 Z`} fill={k ? '#5a6070' : '#2e3e5e'} stroke={INK} strokeWidth="7" />
        <rect x={x - 76} y={y - 210} width="152" height="40" fill={k ? '#4a5060' : '#24324c'} stroke={INK} strokeWidth="5" />
        <path d={`M${x - 80} ${y - 170} Q${x - 90} ${y} ${x - 60} ${y + 20} H${x + 190} Q${x + 220} ${y + 10} ${x + 200} ${y - 40} Q${x + 140} ${y - 120} ${x + 70} ${y - 170} Z`} fill={k ? '#c8c8c0' : '#e8e6de'} stroke={INK} strokeWidth="7" />
        <path d={`M${x - 70} ${y + 8} H${x + 200}`} stroke="#8a8a84" strokeWidth="12" />
        {[0, 1, 2].map((j) => <path key={j} d={`M${x + 10 + j * 30} ${y - 140 + j * 20} l40 -10`} stroke="#4a4a48" strokeWidth="5" />)}
      </g>; })}
      <rect width="1080" height="1920" fill="#000" opacity="0.15" />
    </>);
  }

  if (m === 'setapak' || m === 'setapak_kosong' || m === 'lorong_akar') return svg(<>
    <rect width="1080" height="1920" fill="#060908" />
    <Beringin x={540} y={1000} s={1.5} f={f} akar={16} />
    <Karang d="M0 300 Q160 500 220 900 Q260 1300 140 1920 L0 1920 Z" /><Karang d="M1080 260 Q900 520 860 900 Q820 1300 960 1920 L1080 1920 Z" />
    <Setapak f={f} top={950} />
    {m === 'lorong_akar' && Array.from({length: 7}, (_, i) => <path key={i} d={`M${120 + i * 140} 0 Q${140 + i * 140 + Math.sin(f / 18 + i) * 30} 500 ${110 + i * 140 + Math.sin(f / 14 + i) * 40} ${800 + (i % 3) * 150}`} stroke="#3a2e22" strokeWidth="14" fill="none" />)}
    {m !== 'lorong_akar' && <><Petilasan x={170} y={1180} s={0.45} f={f} /><Petilasan x={920} y={1150} s={0.4} f={f + 40} /></>}
    <circle cx="540" cy="900" r="260" fill={ORANYE} opacity={0.06 + 0.03 * Math.sin(f / 6)} />
    <Kabut y={1300} f={f} o={0.3} /><Kabut y={1700} f={f + 90} o={0.25} />
  </>);

  if (m === 'bara' || m === 'bara_padam') {
    const padam = m === 'bara_padam' ? 1 - ease((T - 0.15) / 0.7) : 1;
    return svg(<>
      <rect width="1080" height="1920" fill="#080604" />
      {m === 'bara' && <><rect x="240" y="0" width="600" height="1100" fill="#1a1008" stroke={KAYU_L} strokeWidth="14" /><path d={`M250 0 H830 V${720 + Math.sin(f / 10) * 20} Q540 ${800 + Math.sin(f / 8) * 30} 250 ${700 + Math.sin(f / 9) * 20} Z`} fill="#c8c2b2" opacity="0.8" />{[0, 1, 2, 3].map((i) => <path key={i} d={`M${330 + i * 150} 20 Q${320 + i * 150 + Math.sin(f / 12 + i) * 16} 400 ${340 + i * 150} ${680}`} stroke="#9a9484" strokeWidth="6" fill="none" />)}</>}
      <rect x="0" y="1100" width="1080" height="820" fill={BATU_D} /><rect x="0" y="1100" width="1080" height="820" fill="url(#sr-lumut)" opacity="0.35" />
      <Mangkuk x={540} y={1380} s={2.1} f={f} nyala={padam} />
      <Asap x={540} y={1250} f={f} h={1000} o={0.4 + 0.3 * (1 - padam)} w={2} />
      {padam > 0.1 && Array.from({length: 8}, (_, i) => { const p = md(f / 30 + i / 8, 1); return <circle key={i} cx={460 + i * 22 + Math.sin(f / 7 + i) * 30} cy={1260 - p * 500} r="4" fill={BARA} opacity={padam * (1 - p)} />; })}
    </>);
  }

  if (m === 'petilasan_lilin') return svg(<>
    <rect width="1080" height="1920" fill="#070907" />
    <Beringin x={300} y={900} s={0.9} f={f} akar={8} />
    <rect x="0" y="1350" width="1080" height="570" fill={BATU_D} /><rect x="0" y="1350" width="1080" height="570" fill="url(#sr-lumut)" opacity="0.3" />
    <Petilasan x={560} y={1400} s={1.25} f={f} lilin />
    {[0, 1, 2, 3, 4].map((i) => <circle key={i} cx={470 + i * 40} cy={1430} r="14" fill={['#c8283a', '#f0e8d8', '#e8c84a', '#c8283a', '#f0e8d8'][i]} />)}
    <Asap x={560} y={1360} f={f} h={600} o={0.3} />
    <Kabut y={1700} f={f} o={0.25} />
  </>);

  if (m === 'pagar') {
    const gr = Math.sin(f / 5) * 3 * ease(T * 2);
    return svg(<>
      <Langit f={f} h={900} />
      <Laut y={900} f={f} h={1020} />
      {[160, 400, 640, 880].map((x) => <rect key={x} x={x - 14} y="500" width="28" height="1420" fill="#5a3a26" stroke={INK} strokeWidth="5" />)}
      {[720, 1100].map((y) => <rect key={y} x="0" y={y - 20} width="1080" height="40" fill="#6a4228" stroke={INK} strokeWidth="5" />)}
      {Array.from({length: 18}, (_, i) => <circle key={i} cx={(i * 97) % 1080} cy={706 + (i % 3) * 12} r={6 + (i % 3) * 3} fill="#a85a2a" opacity="0.8" />)}
      {Array.from({length: 10}, (_, i) => { const p = md(f / 30 + i / 10, 1); return <circle key={'e' + i} cx={100 + (i * 113) % 900} cy={740 + p * 120} r="5" fill="#cfe0e8" opacity={0.6 * (1 - p)} />; })}
      {/* lengan kemeja flanel + kepalan tangan menggenggam palang atas pagar (jari melingkar, buku jari) */}
      <g transform={`translate(0 ${gr})`}>
        <path d="M1140 1700 L700 820 L900 720 L1180 1300 Z" fill="#7a2a26" stroke={INK} strokeWidth="9" />
        {[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M${1150 - i * 70} ${1640 - i * 150} L${740 + i * 30} ${840 - i * 22}`} stroke="#2a0e0c" strokeWidth="8" opacity="0.55" />)}
        <path d="M700 820 L900 720 L930 770 L730 870 Z" fill="#561c1a" stroke={INK} strokeWidth="6" />
        <path d="M520 640 Q560 600 700 610 Q860 640 900 720 Q880 810 760 850 Q620 860 540 820 Z" fill="#c08a62" stroke={INK} strokeWidth="8" />
        {[0, 1, 2, 3].map((i) => <g key={'j' + i}><path d={`M${470 + i * 70} 690 h64 v86 q-32 26 -64 0 Z`} fill="#c08a62" stroke={INK} strokeWidth="7" /><path d={`M${484 + i * 70} 690 q18 -14 36 0`} stroke="#8e5e3c" strokeWidth="6" fill="none" /><ellipse cx={502 + i * 70} cy="762" rx="18" ry="10" fill="#e6c4a8" stroke="#8e5e3c" strokeWidth="3" /></g>)}
        <path d="M640 840 Q600 900 540 880 Q520 850 560 830" fill="#c08a62" stroke={INK} strokeWidth="7" />
      </g>
    </>);
  }

  if (m === 'laut_atas') {
    const beku = ease((T - 0.3) / 0.15);
    return svg(<>
      <Laut y={0} f={f} h={1920} beku={beku} />
      {Array.from({length: 5}, (_, i) => { const p = md(f * (1 - beku) / 50 + i / 5, 1); const y = 300 + i * 300; return <path key={i} d={`M-40 ${y + p * 60} Q200 ${y - 40} 420 ${y + p * 60} T900 ${y} T1200 ${y + 30}`} stroke={BUIH} strokeWidth={beku > 0.5 ? 16 : 16 * (1 - p)} fill="none" opacity={beku > 0.5 ? 0.75 : 0.7 * (1 - p)} />; })}
      <Karang d="M0 1300 Q200 1240 360 1420 Q520 1600 700 1560 Q900 1520 1080 1700 L1080 1920 L0 1920 Z" />
      <Karang d="M0 0 L1080 0 L1080 160 Q800 260 540 180 Q300 120 0 240 Z" />
      <rect width="1080" height="1920" fill="#1a2a3a" opacity={0.15 * beku} />
    </>);
  }

  if (m === 'akar_dekat') return svg(<>
    <rect width="1080" height="1920" fill="#050705" />
    <circle cx={540 + Math.sin(f / 20) * 120} cy={900} r="600" fill={ORANYE} opacity={0.12 + 0.04 * Math.sin(f / 5)} />
    {[0, 1, 2, 3, 4].map((i) => <g key={i}><path d={`M${-100 + i * 260} 0 Q${80 + i * 240} 800 ${-40 + i * 280} 1920`} stroke="#3a2a1c" strokeWidth={130 - i * 10} fill="none" /><path d={`M${-100 + i * 260} 0 Q${80 + i * 240} 800 ${-40 + i * 280} 1920`} stroke="url(#sr-lumut)" strokeWidth={70 - i * 8} fill="none" opacity="0.6" /><path d={`M${-60 + i * 260} 200 Q${110 + i * 240} 900 ${0 + i * 280} 1700`} stroke="#c88a4a" strokeWidth="6" fill="none" opacity="0.35" /></g>)}
    {Array.from({length: 10}, (_, i) => { const p = md(f / 22 + i / 10, 1); return <circle key={'t' + i} cx={150 + (i * 97) % 800} cy={300 + p * 1400} r="7" fill="#b8d0d8" opacity={0.5 * (1 - p)} />; })}
  </>);

  if (m === 'celah') return svg(<>
    <rect width="1080" height="1920" fill="#060806" />
    <path d="M520 0 Q480 800 560 1920 L1080 1920 L1080 0 Z" fill="#1e1610" stroke={INK} strokeWidth="8" />
    <path d="M760 0 Q700 900 800 1920 L1080 1920 L1080 0 Z" fill="#2a1e14" />
    <path d="M640 200 Q600 900 680 1600 L760 1600 Q700 900 740 200 Z" fill="#000" />
    {ease((T - 0.55) / 0.2) > 0 && <g opacity={ease((T - 0.55) / 0.2) * (0.6 + 0.4 * Math.sin(f / 3))}><circle cx="690" cy="760" r="7" fill="#ff3a2a" /><circle cx="716" cy="760" r="7" fill="#ff3a2a" /></g>}
    {Array.from({length: 8}, (_, i) => <path key={i} d={`M${560 + i * 60} 0 q${Math.sin(f / 15 + i) * 18} 260 ${Math.sin(f / 12 + i) * 24} ${420 + (i % 3) * 140}`} stroke="#3a2e22" strokeWidth="6" fill="none" />)}
    <rect x="0" y="1500" width="1080" height="420" fill={BATU_D} /><rect x="0" y="1500" width="1080" height="420" fill="url(#sr-lumut)" opacity="0.35" />
    <Kabut y={1550} f={f} o={0.3} />
  </>);

  if (m === 'tajuk') return svg(<>
    <Langit f={f} />
    <g transform={`rotate(${Math.sin(f / 30) * 1} 540 0)`}>
      {Array.from({length: 14}, (_, i) => <circle key={i} cx={(i * 173) % 1180 - 50} cy={160 + (i % 4) * 120} r={220 - (i % 3) * 30} fill={i % 2 ? DAUN : DAUN_L} />)}
      <path d="M340 1920 Q420 1100 500 640 L640 640 Q700 1100 760 1920 Z" fill="#1e1610" stroke={INK} strokeWidth="8" />
      {[-1, 1].map((sd) => <path key={sd} d={`M540 760 Q${540 + sd * 300} 600 ${540 + sd * 620} 520`} stroke="#1e1610" strokeWidth="60" fill="none" strokeLinecap="round" />)}
      {Array.from({length: 22}, (_, i) => <path key={'g' + i} d={`M${40 + i * 48} ${480 + (i % 4) * 40} q${Math.sin(f / 15 + i) * 20} 400 ${Math.sin(f / 11 + i) * 34} ${700 + (i % 5) * 160}`} stroke="#4a3a28" strokeWidth={5 + (i % 3) * 2} fill="none" />)}
    </g>
    <Kabut y={1700} f={f} o={0.25} />
  </>);

  if (m === 'akar_tirai') return svg(<>
    <rect width="1080" height="1920" fill="#060806" />
    <path d="M140 0 Q100 900 160 1920 L320 1920 Q260 900 300 0 Z" fill="#1e1610" /><path d="M820 0 Q780 900 860 1920 L1000 1920 Q940 900 980 0 Z" fill="#1e1610" />
    {/* sorot senter HP menyapu ke atas */}
    <path d={`M540 2100 L${380 + Math.sin(f / 20) * 120} 300 L${700 + Math.sin(f / 20) * 120} 300 Z`} fill="#f4f0e0" opacity={0.08 + 0.03 * Math.sin(f / 4)} />
    <ellipse cx={540 + Math.sin(f / 20) * 120} cy="420" rx="200" ry="160" fill="#f4f0e0" opacity="0.08" />
    <rect x="0" y="1550" width="1080" height="370" fill={BATU_D} /><rect x="0" y="1550" width="1080" height="370" fill="url(#sr-lumut)" opacity="0.4" />
    <Kabut y={1600} f={f} o={0.3} />
  </>);

  if (m === 'akar_wajah') return svg(<>
    <rect width="1080" height="1920" fill="#050605" />
    {[0, 1, 2].map((i) => <path key={i} d={`M${100 + i * 160} 0 Q${80 + i * 150} 1000 ${120 + i * 170} 1920`} stroke={i === 1 ? '#4a3626' : '#2e2218'} strokeWidth={90 - i * 10} fill="none" />)}
    {[0, 1, 2].map((i) => <path key={'r' + i} d={`M${120 + i * 160} 100 Q${100 + i * 150} 1000 ${140 + i * 170} 1800`} stroke="#6a5a3a" strokeWidth="6" fill="none" opacity="0.5" />)}
    <path d="M900 0 Q880 1000 940 1920" stroke="#2e2218" strokeWidth="120" fill="none" />
    <circle cx="540" cy="800" r="520" fill="#3a2a1a" opacity={0.18 + 0.05 * Math.sin(f / 6)} />
  </>);

  if (m === 'karang' || m === 'karang_tepi') return svg(<>
    <Langit f={f} h={1100} />
    <Laut y={1000} f={f} h={920} />
    {m === 'karang' && <><Beringin x={850} y={1100} s={0.7} f={f} akar={6} /><rect x="160" y="640" width="90" height="480" fill="url(#sr-lumut)" stroke={INK} strokeWidth="6" /><path d="M140 640 L280 600 L280 660 L140 660 Z" fill={BATU} /><Bohlam x={200} y={660} f={f} s={0.8} on={0.6} /></>}
    {m === 'karang_tepi' && <><Karang d="M-40 1920 L-40 1100 Q200 1000 460 1080 Q700 1150 760 1400 Q820 1700 700 1920 Z" />{Array.from({length: 10}, (_, i) => { const p = md(f / 18 + i / 10, 1); return <circle key={i} cx={200 + (i * 71) % 500} cy={1080 + p * 600} r="6" fill="#b8d0d8" opacity={0.6 * (1 - p)} />; })}</>}
    {Array.from({length: 4}, (_, i) => { const p = md(f / 40 + i / 4, 1); return <path key={'o' + i} d={`M${i * 300 - 60} ${1240 - p * 120} q120 ${-80 * (1 - p)} 280 0`} stroke={BUIH} strokeWidth={18 * (1 - p)} fill="none" opacity={0.7 * (1 - p)} />; })}
    <Kabut y={1300} f={f} o={0.25} />
  </>);

  if (m === 'jalan_pesisir' || m === 'jalan_aspal') {
    const aspal = m === 'jalan_aspal';
    return svg(<>
      <Langit f={f} h={1100} />
      {!aspal && <><path d="M520 900 Q640 640 780 620 Q900 640 1000 900 Z" fill={KARANG_D} /><Beringin x={720} y={820} s={0.32} f={f} akar={4} /><Beringin x={850} y={830} s={0.28} f={f + 20} akar={4} /><Laut y={900} f={f} h={200} /></>}
      {aspal && <>{Array.from({length: 18}, (_, i) => <circle key={i} cx={420 + (i * 37) % 260} cy={880 + (i % 3) * 8} r="4" fill={['#ffd28a', '#fff4d8', '#ff9a5a'][i % 3]} opacity={0.5 + 0.4 * Math.sin(f / 5 + i)} />)}<rect x="0" y="900" width="1080" height="40" fill="#0a1018" /></>}
      <rect x="0" y="900" width="1080" height="1020" fill="#0e1210" />
      <path d="M470 900 L610 900 L1080 1920 L0 1920 Z" fill="#26282a" />
      {Array.from({length: 8}, (_, i) => { const p = md(i / 8 + f / (aspal ? 18 : 60), 1); const y = 900 + Math.pow(p, 2) * 1020; return <rect key={i} x={540 - 4 - p * 16} y={y} width={8 + p * 32} height={20 + p * 120} fill="#c8c4a8" opacity={0.7} />; })}
      {Array.from({length: 6}, (_, i) => { const p = md(i / 6 + f / (aspal ? 20 : 70), 1); const y = 900 + Math.pow(p, 2) * 1020; return <g key={'t' + i}><rect x={420 - p * 420} y={y - 40 - p * 300} width={6 + p * 20} height={40 + p * 300} fill="#2a2a28" /><circle cx={420 - p * 420} cy={y - 40 - p * 300} r={4 + p * 16} fill={ORANYE} opacity={aspal ? 0.7 : 0.3} /></g>; })}
      {aspal && <path d="M540 1920 L300 940 L780 940 Z" fill="#fff4c8" opacity={0.07 + 0.02 * Math.sin(f)} />}
      <Kabut y={1000} f={f * 3} o={0.3} />
    </>);
  }

  if (m === 'jok') return svg(<>
    <rect width="1080" height="1920" fill="#0c0a08" />
    <rect x="0" y="0" width="1080" height="1920" fill="#5a4a3a" opacity="0.4" />
    {Array.from({length: 12}, (_, i) => <path key={i} d={`M0 ${i * 170} H1080`} stroke="#2a2018" strokeWidth="6" />)}
    <circle cx={540 + Math.sin(f / 18) * 20} cy="200" r="600" fill="#ffd28a" opacity={0.14 + 0.03 * Math.sin(f / 4)} />
    {/* motor dari atas: jok terangkat, bagasi terbuka */}
    <path d="M300 500 Q540 380 780 500 L800 1500 Q540 1640 280 1500 Z" fill="#1a1c22" stroke={INK} strokeWidth="8" />
    <path d="M340 560 Q540 470 740 560 L750 1300 Q540 1400 330 1300 Z" fill="#0a0a0c" stroke="#3a3c44" strokeWidth="6" />
    <g transform={`rotate(${-8 - ease(T) * 6} 540 560)`}><path d="M320 560 Q540 460 760 560 L770 300 Q540 160 310 300 Z" fill="#2a2c34" stroke={INK} strokeWidth="8" /><path d="M360 520 Q540 440 720 520" stroke="#5a5c66" strokeWidth="6" fill="none" /></g>
    <rect x="410" y="900" width="200" height="130" rx="20" fill="#3a2a1e" stroke={INK} strokeWidth="5" />
    <path d="M560 1150 q20 -40 50 -10 q-10 40 -50 10 Z" fill="#8a1a24" /><path d="M620 1180 q24 -36 50 0 q-20 36 -50 0 Z" fill="#8a1a24" />
    <rect x="0" y="1650" width="1080" height="270" fill="#1a1410" />
  </>);

  if (m === 'mawar') return svg(<>
    <rect width="1080" height="1920" fill="#08080a" />
    {Array.from({length: 30}, (_, i) => <path key={i} d={`M0 ${i * 64} H1080`} stroke="#141418" strokeWidth="6" />)}
    <circle cx="540" cy="900" r="520" fill="#ffd28a" opacity={0.1 + 0.03 * Math.sin(f / 5)} />
    {[[400, 860, -20], [660, 980, 30]].map(([x, y, r], i) => <g key={i} transform={`translate(${x} ${y + Math.sin(f / 20 + i) * 3}) rotate(${r + Math.sin(f / 30 + i) * 2})`}>
      <path d="M0 -190 Q150 -120 150 40 Q120 170 0 190 Q-40 120 -20 60 Q-120 60 -150 -40 Q-120 -150 0 -190 Z" fill="#7a1220" stroke="#2a0408" strokeWidth="7" /><path d="M-130 -30 Q-20 0 120 -60" stroke="#4a0812" strokeWidth="8" fill="none" /><path d="M0 190 Q10 230 -10 260" stroke="#2a4a22" strokeWidth="10" fill="none" />
      <path d="M-40 -100 Q40 -40 20 100" stroke="#a82838" strokeWidth="10" fill="none" />
      {[0, 1, 2].map((j) => <ellipse key={j} cx={-60 + j * 50} cy={-80 + j * 60} rx="10" ry="14" fill="#e8f0f4" opacity={0.5 + 0.4 * Math.sin(f / 4 + j + i)} />)}
    </g>)}
    {Array.from({length: 5}, (_, i) => { const p = md(f / 26 + i / 5, 1); return <ellipse key={'d' + i} cx={420 + i * 50} cy={1050 + p * 200} rx="6" ry="10" fill="#c8d8e0" opacity={0.5 * (1 - p)} />; })}
  </>);

  if (m === 'jendela') {
    const muncul = ease((T - 0.2) / 0.15) * (1 - ease((T - 0.7) / 0.15));
    return svg(<>
      <rect width="1080" height="1920" fill="#0e0c0a" />
      <rect x="200" y="400" width="680" height="1000" fill="#060a10" stroke="#4a3624" strokeWidth="30" />
      <path d="M540 400 V1400 M200 900 H880" stroke="#4a3624" strokeWidth="22" />
      {Array.from({length: 6}, (_, i) => <path key={i} d={`M${240 + i * 110} 420 L${300 + i * 110} 1380`} stroke="#9ab0c0" strokeWidth="3" opacity={0.08 + 0.05 * Math.sin(f / 8 + i)} />)}
      <path d="M560 420 Q600 700 590 880 L860 880 L860 420 Z" fill="#14181e" opacity="0.6" />
      <g opacity={muncul}><ellipse cx="700" cy="700" rx="120" ry="160" fill="#000" opacity="0.6" /><circle cx="668" cy="690" r="13" fill="#ff2a1a" /><circle cx="732" cy="690" r="13" fill="#ff2a1a" /><circle cx="700" cy="690" r="70" fill="#ff2a1a" opacity="0.12" /></g>
      <rect x="150" y="1400" width="780" height="50" fill="#4a3624" />
      <circle cx="540" cy="1700" r="400" fill="#ffd28a" opacity="0.06" />
    </>);
  }

  if (m === 'ombak_bulan') return svg(<>
    <Langit f={f} h={1000} bulan />
    <Laut y={900} f={f} h={1020} />
    <path d="M790 900 L700 1900 L880 1900 Z" fill="#dfe6e8" opacity={0.06 + 0.03 * Math.sin(f / 3)} />
    <Karang d="M-40 1920 L-40 1400 Q120 1260 300 1340 Q460 1420 520 1600 Q560 1780 480 1920 Z" />
    <Karang d="M1120 1920 L1120 1500 Q960 1420 820 1520 Q720 1640 760 1920 Z" />
    {(() => { const p = md(f / 50, 1); const h = Math.sin(p * Math.PI); return <g opacity={h}>{Array.from({length: 14}, (_, i) => <circle key={i} cx={320 + Math.cos(i) * 200 * p + i * 10} cy={1340 - h * 300 + Math.sin(i * 2) * 80} r={20 + (i % 3) * 14} fill={BUIH} opacity="0.7" />)}</g>; })()}
    <Kabut y={1200} f={f} o={0.2} />
  </>);

  return svg(<rect width="1080" height="1920" fill="#f0a" />);
};
export default Srandil;
