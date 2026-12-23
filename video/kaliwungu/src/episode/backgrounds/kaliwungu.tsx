import React from 'react';
import type {AssetProps} from '../../engine/types';

// Stasiun Kaliwungu malam — "Ciri Geometri Utama": peron panjang beton sempit, atap seng tua bertiang besi hijau kusam, dua jalur rel lurus
// memanjang ke kabut gelap, bangku besi kosong, papan nama stasiun biru-putih diterangi lampu kuning pucat.
// Warna khas: hijau gelap lumut atap seng + kuning redup lampu peron. SEMUA pose bergerak (lampu berkedip, ngengat, kabut, kereta, jarum jam).
const INK = '#040505';
const BETON = '#6a6a62', BETON_D = '#46463f', BETON_L = '#8a8a80', HIJAU = '#2e4a36', HIJAU_D = '#1c3022', SENG = '#3a4a3a', SENG_D = '#243024',
  REL = '#8a6a4a', KERIKIL = '#3a3a36', LAMPU = '#ffe29a', LANGIT = '#081220', KABUT = '#8a98a8', BIRU = '#1e4a9a';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const md = (a: number, b: number) => ((a % b) + b) % b;

const Defs = () => <defs>
  <filter id="kw-bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="26" /></filter>
  <filter id="kw-bl2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8" /></filter>
  <radialGradient id="kw-lampu" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor={LAMPU} stopOpacity="0.55" /><stop offset="1" stopColor={LAMPU} stopOpacity="0" /></radialGradient>
</defs>;
const Kabut: React.FC<{y: number; f: number; o?: number}> = ({y, f, o = 0.3}) => <g opacity={o} filter="url(#kw-bl)">
  <ellipse cx={md(f * 1.1, 1700) - 300} cy={y} rx="560" ry="90" fill={KABUT} />
  <ellipse cx={md(f * 0.7 + 800, 1700) - 300} cy={y + 120} rx="480" ry="70" fill={KABUT} />
</g>;
const Ngengat: React.FC<{x: number; y: number; f: number; n?: number}> = ({x, y, f, n = 4}) => <g>{Array.from({length: n}, (_, i) => <circle key={i} cx={x + Math.sin(f / 5 + i * 2) * 50} cy={y + Math.cos(f / 4 + i * 3) * 34} r="3" fill="#fff4d0" opacity="0.8" />)}</g>;
// kedip neon: nilai 0..1
const kedip = (f: number, seed: number, rusak = 0) => { const a = Math.sin(f * 0.9 + seed) + Math.sin(f * 2.3 + seed * 2); return rusak > 0 && a > 1.5 - rusak ? 0.15 : 1; };
// peron dalam perspektif: platform kiri, rel kanan, atap seng & tiang hijau, lampu tergantung — titik hilang (vx, vy)
const Peron: React.FC<{f: number; vx?: number; vy?: number; terang?: number; ujungGelap?: boolean}> = ({f, vx = 620, vy = 900, terang = 1, ujungGelap}) => {
  const P = (t: number, x0: number, y0: number) => [vx + (x0 - vx) * t, vy + (y0 - vy) * t];
  const depths = [1, 0.62, 0.4, 0.27, 0.18, 0.12];
  return <g>
    <rect width="1080" height="1920" fill={LANGIT} />
    <path d={`M${vx} ${vy} L1080 ${vy + 300} L1080 1920 L${vx} ${vy} Z`} fill={KERIKIL} />
    {[0, 1, 2, 3].map((i) => <path key={i} d={`M${vx + 4 + i * 4} ${vy} L${700 + i * 120} 1920`} stroke={REL} strokeWidth={6 + i} />)}
    {Array.from({length: 10}, (_, i) => { const t = Math.pow((i + 1) / 10, 2); const y = vy + t * (1920 - vy); return <path key={'b' + i} d={`M${vx + t * 40} ${y} L${vx + t * 900} ${y}`} stroke="#2a2018" strokeWidth={2 + t * 16} />; })}
    <path d={`M${vx} ${vy} L${vx} ${vy} L620 1920 L-200 1920 Z`} fill={BETON} />
    <path d={`M${vx} ${vy} L620 1920`} stroke="#d8c860" strokeWidth="16" opacity="0.6" />
    {Array.from({length: 8}, (_, i) => { const t = Math.pow((i + 1) / 8, 1.8); const [x1, y1] = P(t, -200, 1920); const [x2] = P(t, 620, 1920); return <path key={'g' + i} d={`M${x1} ${y1} L${x2} ${y1}`} stroke={BETON_D} strokeWidth={1 + t * 4} />; })}
    <path d={`M${vx} ${vy - 10} L-200 ${vy - 700} L-200 ${vy - 900} L${vx} ${vy - 20} Z`} fill={SENG_D} />
    <path d={`M${vx} ${vy - 20} L-200 ${vy - 900} L1280 ${vy - 900} L${vx + 4} ${vy - 22} Z`} fill={SENG} />
    {Array.from({length: 14}, (_, i) => <path key={'s' + i} d={`M${vx} ${vy - 20} L${-200 + i * 110} ${vy - 900}`} stroke={SENG_D} strokeWidth="5" />)}
    {depths.map((t, i) => { const [x, y] = P(t, 80, 1920); const [, ty] = P(t, 80, vy - 900); const w = 8 + t * 46; const [lx, ly] = P(t, 360, vy - 820); const on = kedip(f, i * 3, ujungGelap && i === depths.length - 1 ? 1.2 : i === 2 ? 0.4 : 0) * terang * (ujungGelap && i >= depths.length - 2 ? 0.3 : 1); return <g key={'t' + i}>
      <rect x={x - w / 2} y={ty} width={w} height={y - ty} fill={HIJAU} stroke={INK} strokeWidth={1 + t * 4} />
      <rect x={x - w / 2} y={ty} width={w * 0.3} height={y - ty} fill={HIJAU_D} />
      <rect x={lx - 60 * t - 8} y={ly} width={120 * t + 16} height={10 + 14 * t} rx="4" fill={on > 0.5 ? '#fff4d8' : '#5a5850'} />
      <ellipse cx={lx} cy={ly + 200 * t} rx={260 * t + 40} ry={360 * t + 50} fill="url(#kw-lampu)" opacity={on} />
    </g>; })}
    <Kabut y={vy + 40} f={f} o={0.4} />
  </g>;
};
const Bangku: React.FC<{x: number; y: number; s: number}> = ({x, y, s}) => <g transform={`translate(${x} ${y}) scale(${s})`}>
  <rect x="-300" y="-120" width="600" height="30" rx="6" fill="#4a6a52" stroke={INK} strokeWidth="6" />
  <rect x="-300" y="-230" width="600" height="26" rx="6" fill="#4a6a52" stroke={INK} strokeWidth="6" /><rect x="-300" y="-190" width="600" height="20" rx="6" fill="#3e5a46" stroke={INK} strokeWidth="5" />
  {[-260, 260].map((lx) => <path key={lx} d={`M${lx} -230 V0 M${lx - 30} 0 H${lx + 30}`} stroke="#22322a" strokeWidth="16" />)}
</g>;

const Kaliwungu: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const m = pose ?? 'peron_wide';
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920"><Defs />{c}</svg>;

  if (m === 'peron_wide' || m === 'peron_jalan' || m === 'peron_gelap' || m === 'ujung_kabut' || m === 'bangku_kosong' || m === 'bangku') {
    const gelap = m === 'peron_gelap' || m === 'ujung_kabut';
    return svg(<>
      <Peron f={f} terang={gelap ? 0.75 : 1} ujungGelap={gelap} />
      {(m === 'bangku' || m === 'bangku_kosong' || m === 'ujung_kabut') && <Bangku x={420} y={1720} s={0.9} />}
      {m === 'peron_wide' && <><rect x="140" y="1230" width="190" height="80" rx="6" fill={BIRU} stroke="#e8e8e8" strokeWidth="5" /><rect x="200" y="1310" width="10" height="200" fill="#2a2a2a" /><rect x="260" y="1310" width="10" height="200" fill="#2a2a2a" /><text x="235" y="1282" textAnchor="middle" fontFamily="Arial" fontWeight="900" fontSize="26" fill="#fff">KALIWUNGU</text></>}
      {m === 'ujung_kabut' && <g filter="url(#kw-bl)"><ellipse cx="640" cy="950" rx="300" ry="140" fill="#c8ccd0" opacity={0.25 + 0.1 * Math.sin(f / 10)} /></g>}
      <Ngengat x={300} y={1000} f={f} />
      <Kabut y={1500} f={f + 40} o={0.18} />
    </>);
  }

  if (m === 'kereta_jauh' || m === 'kereta_datang' || m === 'rel_kabut') {
    const datang = m === 'kereta_datang'; const pergi = m === 'kereta_jauh';
    const s = pergi ? 1 - ease(T) * 0.85 : datang ? 0.1 + ease(T) * 0.6 : 0;
    return svg(<>
      <rect width="1080" height="1920" fill={LANGIT} />
      <path d="M540 820 L1180 1920 L-100 1920 Z" fill={KERIKIL} />
      {[[-1, 0], [1, 0], [-1, 1], [1, 1]].map(([sd, tr], i) => <path key={i} d={`M${540 + sd * 6 + (tr ? 40 : -40) * 0.1} 820 L${540 + (tr ? 260 : -260) + sd * 150} 1920`} stroke={REL} strokeWidth="10" />)}
      {Array.from({length: 12}, (_, i) => { const p = md(i / 12 + (datang ? f / 80 : 0), 1); const t = Math.pow(p, 2); const y = 820 + t * 1100; return <path key={i} d={`M${540 - 20 - t * 620} ${y} H${540 + 20 + t * 620}`} stroke="#2a2018" strokeWidth={2 + t * 18} />; })}
      {pergi && <g transform={`translate(540 ${820 + s * 500}) scale(${s})`}><rect x="-300" y="-500" width="600" height="520" rx="40" fill="#2a2e36" stroke={INK} strokeWidth="10" />{[-200, 200].map((x) => <g key={x}><circle cx={x} cy="-60" r="36" fill="#ff2a1a" /><circle cx={x} cy="-60" r="120" fill="#ff2a1a" opacity="0.2" /></g>)}<rect x="-120" y="-420" width="240" height="200" fill="#ffe8b0" opacity="0.4" /></g>}
      {datang && <g transform={`translate(540 ${820 + s * 400})`}><path d={`M0 0 L${-600 * s - 200} 900 L${600 * s + 200} 900 Z`} fill={LAMPU} opacity="0.12" /><g transform={`scale(${s})`}><rect x="-320" y="-560" width="640" height="560" rx="60" fill="#d8d0b8" stroke={INK} strokeWidth="10" /><rect x="-240" y="-480" width="480" height="180" rx="20" fill="#1a2030" />{[-200, 200].map((x) => <g key={x}><circle cx={x} cy="-140" r="44" fill="#fff8e0" /><circle cx={x} cy="-140" r="160" fill={LAMPU} opacity="0.35" /></g>)}<rect x="-320" y="-260" width="640" height="40" fill="#c83a2a" /></g></g>}
      <g filter="url(#kw-bl)">{[0, 1, 2].map((i) => <ellipse key={i} cx={md(f * (0.6 + i * 0.3) + i * 400, 1600) - 260} cy={820 + i * 90} rx="520" ry="120" fill={KABUT} opacity={0.35 - i * 0.07} />)}</g>
      {m === 'rel_kabut' && <Kabut y={1300} f={f} o={0.25} />}
    </>);
  }

  if (m === 'papan_nama') return svg(<>
    <rect width="1080" height="1920" fill="#0a0e14" />
    <ellipse cx="540" cy="760" rx="620" ry="560" fill="url(#kw-lampu)" opacity={0.8 * kedip(f, 1, 0.2)} />
    <rect x="300" y="300" width="480" height="18" fill="#3a3a36" /><rect x="420" y="250" width="240" height="60" rx="10" fill="#fff4d8" opacity={kedip(f, 1, 0.2)} />
    <rect x="230" y="1000" width="40" height="920" fill="#2a2a2a" /><rect x="810" y="1000" width="40" height="920" fill="#2a2a2a" />
    <g transform={`rotate(${Math.sin(f / 40) * 0.6} 540 820)`}>
      <rect x="120" y="640" width="840" height="380" rx="14" fill={BIRU} stroke="#e8e8e8" strokeWidth="14" />
      <text x="540" y="830" textAnchor="middle" fontFamily="Arial Black, Arial" fontWeight="900" fontSize="120" fill="#f4f4f0">KALIWUNGU</text>
      <rect x="160" y="870" width="760" height="10" fill="#f4f4f0" />
      <text x="540" y="960" textAnchor="middle" fontFamily="Arial" fontWeight="700" fontSize="52" fill="#d8e0f0">+ 4 m</text>
      {Array.from({length: 10}, (_, i) => <circle key={i} cx={150 + (i * 89) % 780} cy={660 + (i * 53) % 340} r={6 + (i % 3) * 6} fill="#8a5a2a" opacity="0.55" />)}
    </g>
    <Ngengat x={540} y={500} f={f} n={6} />
  </>);

  if (m === 'neon' || m === 'neon_padam') {
    const padam = m === 'neon_padam' ? (T > 0.6 ? 0 : kedip(f, 2, 1)) : kedip(f, 4, 0.8);
    return svg(<>
      <rect width="1080" height="1920" fill={SENG_D} />
      {Array.from({length: 12}, (_, i) => <path key={i} d={`M${i * 100} 0 V1920`} stroke={SENG} strokeWidth="40" />)}
      <rect width="1080" height="1920" fill="#000" opacity={0.6 - padam * 0.35} />
      <rect x="120" y="800" width="840" height="50" fill="#3a3a36" stroke={INK} strokeWidth="6" />
      <rect x="140" y="850" width="800" height="60" rx="30" fill={padam > 0.5 ? '#fffaf0' : '#6a6862'} stroke="#c8c4b8" strokeWidth="4" />
      <ellipse cx="540" cy="880" rx="700" ry="400" fill="url(#kw-lampu)" opacity={padam} />
      {[0, 1, 2].map((i) => <path key={i} d={`M${300 + i * 240} 940 q20 20 0 40 q-20 20 0 40`} stroke="#fff4d0" strokeWidth="3" fill="none" opacity={padam * (0.3 + 0.3 * Math.sin(f + i))} />)}
      <Ngengat x={540} y={1000} f={f} n={padam > 0.5 ? 6 : 0} />
      <path d="M300 800 V600 M780 800 V600" stroke="#2a2a2a" strokeWidth="8" />
    </>);
  }

  if (m === 'embun') return svg(<>
    <rect width="1080" height="1920" fill="#0c1410" />
    <ellipse cx="540" cy="700" rx="600" ry="600" fill="url(#kw-lampu)" opacity="0.5" />
    <rect x="360" y="-40" width="360" height="2000" fill={HIJAU} stroke={INK} strokeWidth="10" />
    <rect x="360" y="-40" width="100" height="2000" fill={HIJAU_D} /><rect x="640" y="-40" width="30" height="2000" fill="#5a7a62" opacity="0.6" />
    {Array.from({length: 26}, (_, i) => <path key={'c' + i} d={`M${370 + (i * 53) % 330} ${(i * 211) % 1900} q20 -10 40 4`} stroke="#6a4a2a" strokeWidth="8" opacity="0.6" />)}
    {Array.from({length: 40}, (_, i) => { const x = 380 + (i * 37) % 320, y = 100 + (i * 97) % 1700; const grow = ease(T * 1.5 - (i % 5) * 0.1); return <g key={i}><circle cx={x} cy={y} r={4 + grow * 6} fill="#d8eaf4" opacity="0.75" stroke="#6a8aa0" strokeWidth="2" /><circle cx={x - 2} cy={y - 2} r="2" fill="#fff" /></g>; })}
    {[0, 1, 2].map((i) => { const p = md(f / 30 + i / 3, 1); return <ellipse key={'t' + i} cx={460 + i * 80} cy={400 + p * 1300} rx="6" ry="12" fill="#d8eaf4" opacity={0.8 * (1 - p)} />; })}
  </>);

  if (m === 'rel_atas') return svg(<>
    <rect width="1080" height="1920" fill={KERIKIL} />
    {Array.from({length: 80}, (_, i) => <circle key={i} cx={(i * 131) % 1080} cy={(i * 97) % 1920} r={4 + (i % 3) * 3} fill="#4a4a44" />)}
    {Array.from({length: 16}, (_, i) => <rect key={i} x="140" y={i * 130 - md(f * 2, 130)} width="800" height="50" fill="#3a2a1e" stroke={INK} strokeWidth="4" />)}
    {[340, 740].map((x) => <rect key={x} x={x - 12} y="0" width="24" height="1920" fill={REL} stroke="#4a3220" strokeWidth="4" />)}
    <rect x="0" y="0" width="1080" height="900" fill="#0a1220" opacity="0.55" />
    <g filter="url(#kw-bl)">{[0, 1, 2].map((i) => <ellipse key={i} cx={540 + Math.sin(f / 20 + i) * 200} cy={200 + i * 200} rx="700" ry="200" fill={KABUT} opacity="0.4" />)}</g>
    <circle cx="540" cy="1500" r="500" fill="url(#kw-lampu)" opacity="0.3" />
  </>);

  if (m === 'jam') {
    const ang = 180 + 15 + f * 0.5; // jarum detik berjalan
    return svg(<>
      <rect width="1080" height="1920" fill="#d8d4c4" /><rect width="1080" height="1920" fill="#000" opacity="0.55" />
      <ellipse cx="540" cy="760" rx="600" ry="520" fill="url(#kw-lampu)" opacity="0.6" />
      <rect x="520" y="0" width="40" height="420" fill="#2a2a2a" />
      <circle cx="540" cy="800" r="380" fill="#f4f0e4" stroke="#1e2a22" strokeWidth="34" />
      {Array.from({length: 12}, (_, i) => { const a = i * 30 * Math.PI / 180; return <rect key={i} x="532" y="448" width="16" height={i % 3 ? 30 : 56} fill="#1a1a1a" transform={`rotate(${i * 30} 540 800)`} />; })}
      <path d="M540 800 L540 560" stroke="#1a1a1a" strokeWidth="18" strokeLinecap="round" transform="rotate(180 540 800)" />
      <path d="M540 800 L540 620" stroke="#1a1a1a" strokeWidth="26" strokeLinecap="round" transform="rotate(45 540 800)" />
      <path d="M540 820 L540 500" stroke="#c83a2a" strokeWidth="6" transform={`rotate(${ang} 540 800)`} />
      <circle cx="540" cy="800" r="20" fill="#1a1a1a" />
      <text x="540" y="1010" textAnchor="middle" fontFamily="Arial" fontWeight="700" fontSize="40" fill="#3a3a32">PJKA</text>
    </>);
  }

  if (m === 'tiang_bawah') return svg(<>
    <rect width="1080" height="1920" fill={LANGIT} />
    <path d="M-100 400 L1180 200 L1180 700 L-100 900 Z" fill={SENG} stroke={INK} strokeWidth="8" />
    {Array.from({length: 14}, (_, i) => <path key={i} d={`M${-100 + i * 100} ${400 - i * 15} L${-100 + i * 100} ${900 - i * 15}`} stroke={SENG_D} strokeWidth="8" />)}
    {[0, 1, 2].map((i) => <path key={'r' + i} d={`M${200 + i * 300} ${700 - i * 40} L${540} 1920`} stroke={HIJAU_D} strokeWidth="20" opacity="0.6" />)}
    <path d="M400 1920 L470 760 L610 760 L680 1920 Z" fill={HIJAU} stroke={INK} strokeWidth="10" /><path d="M400 1920 L470 760 L510 760 L470 1920 Z" fill={HIJAU_D} />
    {Array.from({length: 8}, (_, i) => <circle key={i} cx={480 + (i % 3) * 40} cy={900 + i * 120} r="10" fill="#6a4a2a" opacity="0.6" />)}
    <rect x="440" y="760" width="200" height="30" fill={HIJAU_D} />
    <g opacity={kedip(f, 5, 1.1)}><rect x="580" y="820" width="140" height="24" rx="8" fill="#fff4d8" /><ellipse cx="650" cy="900" rx="220" ry="200" fill="url(#kw-lampu)" /></g>
    <Ngengat x={650} y={880} f={f} n={3} />
  </>);

  if (m === 'ujung_peron' || m === 'rel_pagar') return svg(<>
    <rect width="1080" height="1920" fill={LANGIT} />
    <path d="M540 1000 L1180 1920 L-100 1920 Z" fill={KERIKIL} />
    {[-1, 1].map((sd) => <path key={sd} d={`M${540 + sd * 10} 1000 L${540 + sd * 340} 1920`} stroke={REL} strokeWidth="14" />)}
    {Array.from({length: 9}, (_, i) => { const t = Math.pow((i + 1) / 9, 2); const y = 1000 + t * 920; return <path key={i} d={`M${540 - 20 - t * 460} ${y} H${540 + 20 + t * 460}`} stroke="#2a2018" strokeWidth={2 + t * 18} />; })}
    {m === 'ujung_peron' && <><rect x="760" y="540" width="40" height="760" fill={HIJAU} stroke={INK} strokeWidth="6" /><path d="M540 520 L1080 440 L1080 520 L540 560 Z" fill={SENG} /><g opacity={kedip(f, 7, 1.3)}><rect x="800" y="560" width="90" height="16" rx="6" fill="#fff4d8" /><ellipse cx="840" cy="640" rx="260" ry="300" fill="url(#kw-lampu)" /></g><path d="M-100 1300 L860 1300 L1080 1920 L-100 1920 Z" fill={BETON_D} opacity="0.0" /></>}
    {m === 'rel_pagar' && <><path d="M-100 1100 L1180 1100" stroke="#1a1a1a" strokeWidth="0" /><ellipse cx="540" cy="900" rx="500" ry="400" fill="url(#kw-lampu)" opacity="0.3" /></>}
    <g filter="url(#kw-bl)">{[0, 1, 2].map((i) => <ellipse key={i} cx={md(f * (0.5 + i * 0.3) + i * 400, 1600) - 260} cy={1050 + i * 140} rx="540" ry="110" fill={KABUT} opacity={0.32 - i * 0.06} />)}</g>
  </>);

  if (m === 'pocong_wajah' || m === 'kunti_wajah') return svg(<>
    <rect width="1080" height="1920" fill="#080a0c" />
    <ellipse cx="540" cy="760" rx="620" ry="640" fill="url(#kw-lampu)" opacity={0.45 * kedip(f, 9, m === 'pocong_wajah' ? 0.6 : 0.2)} />
    <g filter="url(#kw-bl)"><ellipse cx={md(f, 1600) - 260} cy="1600" rx="600" ry="160" fill={KABUT} opacity="0.25" /></g>
  </>);

  if (m === 'langkah') {
    const ph = f / 3.2;
    return svg(<>
      <rect width="1080" height="1920" fill={BETON} />
      {Array.from({length: 10}, (_, i) => <path key={i} d={`M0 ${md(i * 220 + f * 14, 2200) - 200} H1080`} stroke={BETON_D} strokeWidth="6" />)}
      <ellipse cx="540" cy="900" rx="600" ry="600" fill="url(#kw-lampu)" opacity="0.5" />
      <path d="M1080 0 L1080 1920 L960 1920 L980 0 Z" fill="#d8c860" opacity="0.5" />
      {[0, 1].map((k) => { const sw = Math.sin(ph + k * Math.PI); const x = 380 + k * 300 + sw * 60; const lift = Math.max(0, sw) * 180; const y = 1330 - lift; return <g key={k}>
        <path d={`M${x - 50} -20 L${x - 60} ${y - 190} L${x + 70} ${y - 190} L${x + 60} -20 Z`} fill={k ? '#22262e' : '#2a3040'} stroke={INK} strokeWidth="7" />
        <path d={`M${x - 80} ${y - 170} Q${x - 90} ${y} ${x - 60} ${y + 20} H${x + 180} Q${x + 210} ${y + 10} ${x + 190} ${y - 40} Q${x + 130} ${y - 120} ${x + 70} ${y - 170} Z`} fill="#1a1a1e" stroke={INK} strokeWidth="7" />
        <path d={`M${x - 70} ${y + 8} H${x + 190}`} stroke="#e8e8e8" strokeWidth="12" />
      </g>; })}
      <g transform={`translate(${-md(f * 6, 200)} 0)`}><rect x="760" y="200" width="300" height="700" fill="#2a3a2e" stroke={INK} strokeWidth="8" /><rect x="790" y="240" width="240" height="420" fill="#fff4d8" opacity="0.7" /><text x="910" y="720" textAnchor="middle" fontFamily="Arial" fontWeight="900" fontSize="34" fill="#e8e8e0">PETUGAS</text></g>
    </>);
  }

  if (m === 'pintu_gerbong') return svg(<>
    <rect width="1080" height="1920" fill={LANGIT} />
    <rect x="-40" y="300" width="1160" height="1200" rx="40" fill="#d0ccb8" stroke={INK} strokeWidth="10" />
    <rect x="-40" y="1240" width="1160" height="50" fill="#c83a2a" />
    {[60, 880].map((x) => <rect key={x} x={x} y="420" width="160" height="300" rx="20" fill="#fff4d0" opacity={0.85 + 0.05 * Math.sin(f / 9)} />)}
    <rect x="340" y="380" width="400" height="1120" fill="#fff8e4" stroke={INK} strokeWidth="8" />
    <ellipse cx="540" cy="1000" rx="500" ry="700" fill="#fff4d0" opacity="0.2" />
    {[0, 1, 2].map((i) => <rect key={i} x="360" y={1380 + i * 46} width="360" height="20" fill="#5a5a58" />)}
    <rect x="-40" y="1500" width="1160" height="420" fill={BETON} />
    <path d="M-40 1520 H1120" stroke="#d8c860" strokeWidth="16" opacity="0.6" />
  </>);

  if (m === 'gerbong') return svg(<>
    <rect width="1080" height="1920" fill="#2a2a24" />
    {Array.from({length: 7}, (_, i) => <g key={i}><rect x="60" y={120 + i * 260} width="300" height="180" rx="20" fill="#5a3a2a" stroke={INK} strokeWidth="6" /><rect x="720" y={120 + i * 260} width="300" height="180" rx="20" fill="#5a3a2a" stroke={INK} strokeWidth="6" /></g>)}
    <rect x="400" y="0" width="280" height="1920" fill="#4a4a40" />
    {Array.from({length: 5}, (_, i) => <g key={'l' + i}><rect x="500" y={100 + i * 400} width="80" height="24" rx="8" fill="#fff4d0" /><ellipse cx="540" cy={112 + i * 400} rx="300" ry="200" fill="url(#kw-lampu)" opacity={0.5 + 0.1 * Math.sin(f / 7 + i)} /></g>)}
    <rect width="1080" height="1920" fill="#000" opacity="0.2" />
    <g transform={`translate(${Math.sin(f / 4) * 3} 0)`}><rect x="0" y="0" width="40" height="1920" fill="#14161a" /><rect x="1040" y="0" width="40" height="1920" fill="#14161a" /></g>
  </>);

  if (m === 'pantulan' || m === 'kaca_luar') {
    const muncul = m === 'kaca_luar' ? ease((T - 0.2) / 0.15) * (1 - ease((T - 0.7) / 0.15)) : 0;
    return svg(<>
      <rect width="1080" height="1920" fill="#07090c" />
      <rect x="80" y="300" width="920" height="1200" rx="70" fill="#0a0e14" stroke="#c8c4b0" strokeWidth="30" />
      {Array.from({length: 6}, (_, i) => { const x = md(-f * 50 + i * 360, 2160) - 540; return <circle key={i} cx={x} cy={1100} r="6" fill={LAMPU} opacity="0.6" />; })}
      {m === 'pantulan' && <g opacity={0.55}><ellipse cx="600" cy="800" rx="180" ry="230" fill="#4a4e58" /><path d="M420 1500 Q440 1100 600 1060 Q760 1100 780 1500 Z" fill="#5a2a2e" opacity="0.8" /><path d="M430 700 Q600 560 780 700 L770 760 Q600 680 440 760 Z" fill="#1a1a1a" /><circle cx="560" cy="800" r="12" fill="#1a1a1a" /><circle cx="650" cy="800" r="12" fill="#1a1a1a" />
        <g opacity={0.35 + ease(T) * 0.35}><rect x="190" y="700" width="120" height="380" rx="60" fill="#e8e4d8" /><ellipse cx="250" cy="720" rx="56" ry="66" fill="#e8e4d8" /><path d="M200 740 H300 M200 1000 H300" stroke="#8a8478" strokeWidth="6" /><path d="M140 1080 H360" stroke="#5a5a56" strokeWidth="20" /></g></g>}
      {m === 'kaca_luar' && <g opacity={muncul}><circle cx="500" cy="800" r="14" fill="#ff2a1a" /><circle cx="566" cy="800" r="14" fill="#ff2a1a" /><circle cx="533" cy="800" r="90" fill="#ff2a1a" opacity="0.12" /></g>}
      <path d="M140 360 L400 360" stroke="#8a9ab0" strokeWidth="6" opacity="0.2" />
      {Array.from({length: 5}, (_, i) => <path key={'g' + i} d={`M${120 + i * 200} 340 l120 1100`} stroke="#8a9ab0" strokeWidth="2" opacity="0.08" />)}
    </>);
  }

  return svg(<rect width="1080" height="1920" fill="#f0a" />);
};
export default Kaliwungu;
