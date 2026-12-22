import React from 'react';
import type {AssetProps} from '../../engine/types';

// "Kandang Bubrah": rumah besar mewah dua lantai setengah jadi (malam). Ciri geometri dari naskah:
// sisi kiri berpilar marmer putih mengilap, sisi kanan bata merah terbuka + perancah bambu, pasir & semen di halaman depan,
// satu bohlam kuning gantung tanpa kap. Warna: kuning pucat bohlam + hitam debu semen. SEMUA pose bergerak.
const INK = '#060505';
const BATA = '#8a4232', BATA_D = '#5a2a20', MARMER = '#e8e6e0', MARMER_D = '#b8b4ac', SEMEN = '#6a6a66', SEMEN_D = '#3a3a38', DEBU = '#1a1a18', BAMBU = '#b09a5a', BAMBU_D = '#7a6a3a', PASIR = '#a08a5a', BOHLAM = '#ffe08a', LANGIT = '#0c1424';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const md = (a: number, b: number) => ((a % b) + b) % b;

const Defs = () => <defs>
  <pattern id="kb" width="80" height="36" patternUnits="userSpaceOnUse"><rect width="80" height="36" fill="#3a1e16" /><rect x="2" y="2" width="36" height="14" fill={BATA} /><rect x="42" y="2" width="36" height="14" fill="#7a3a2c" /><rect x="-18" y="20" width="36" height="14" fill="#9a4a38" /><rect x="22" y="20" width="36" height="14" fill={BATA} /><rect x="62" y="20" width="36" height="14" fill="#7e3c2e" /></pattern>
  <filter id="kb-bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="26" /></filter>
</defs>;
const Debu: React.FC<{f: number; n?: number; o?: number}> = ({f, n = 24, o = 0.5}) => <g>
  {Array.from({length: n}, (_, i) => <circle key={i} cx={md(i * 191 + Math.sin(f / 30 + i) * 40, 1080)} cy={md(i * 277 - f * (0.6 + (i % 3) * 0.3), 1920)} r={2 + (i % 3)} fill="#e8e0c8" opacity={o * (0.4 + 0.6 * Math.abs(Math.sin(f / 20 + i)))} />)}
</g>;
// bohlam gantung tanpa kap: titik gantung (x,y0), panjang kabel L, ayun derajat
const Bohlam: React.FC<{x: number; y0: number; L: number; ang: number; on?: number; s?: number}> = ({x, y0, L, ang, on = 1, s = 1}) => {
  const bx = x + Math.sin(ang * Math.PI / 180) * L, by = y0 + Math.cos(ang * Math.PI / 180) * L;
  return <g>
    <path d={`M${x} ${y0} L${bx} ${by}`} stroke="#1a1a1a" strokeWidth={3 * s} />
    <rect x={bx - 8 * s} y={by - 4 * s} width={16 * s} height={16 * s} fill="#3a3a38" />
    <ellipse cx={bx} cy={by + 26 * s} rx={18 * s} ry={24 * s} fill={on > 0.3 ? '#fff4c8' : '#5a5848'} stroke="#8a8670" strokeWidth={2 * s} />
    <ellipse cx={bx} cy={by + 26 * s} rx={160 * s} ry={160 * s} fill={BOHLAM} opacity={0.16 * on} />
    <ellipse cx={bx} cy={by + 26 * s} rx={420 * s} ry={420 * s} fill={BOHLAM} opacity={0.06 * on} />
  </g>;
};
const Perancah: React.FC<{x: number; y: number; w: number; h: number; f: number; s?: number}> = ({x, y, w, h, f, s = 1}) => <g>
  {Array.from({length: Math.ceil(w / (140 * s)) + 1}, (_, i) => <rect key={i} x={x + i * 140 * s} y={y} width={14 * s} height={h} fill={BAMBU} stroke={INK} strokeWidth={2 * s} />)}
  {Array.from({length: Math.ceil(h / (200 * s))}, (_, j) => <g key={'h' + j}><rect x={x - 20 * s} y={y + 60 * s + j * 200 * s} width={w + 40 * s} height={12 * s} fill={BAMBU_D} stroke={INK} strokeWidth={2 * s} />{j % 2 === 0 && <rect x={x} y={y + 50 * s + j * 200 * s} width={w} height={10 * s} fill="#6a5030" />}</g>)}
  {Array.from({length: Math.ceil(w / (140 * s))}, (_, i) => <path key={'x' + i} d={`M${x + i * 140 * s} ${y + 60 * s} L${x + (i + 1) * 140 * s} ${y + 260 * s}`} stroke={BAMBU_D} strokeWidth={6 * s} />)}
  {[0, 1].map((k) => <path key={'t' + k} d={`M${x + 100 * s + k * 300 * s} ${y + 260 * s} q${10 * s} ${40 * s + Math.sin(f / 9 + k) * 10 * s} 0 ${80 * s}`} stroke="#c84a3a" strokeWidth={4 * s} fill="none" />)}
</g>;
// fasad lengkap rumah setengah jadi
const Fasad: React.FC<{f: number; lampu?: number; sx?: number; sy?: number; s?: number}> = ({f, lampu = 1, sx = 0, sy = 0, s = 1}) => <g transform={`translate(${sx} ${sy}) scale(${s})`}>
  {/* badan rumah */}
  <rect x="80" y="560" width="920" height="860" fill={SEMEN_D} stroke={INK} strokeWidth="8" />
  {/* sisi kiri mewah marmer */}
  <rect x="80" y="560" width="460" height="860" fill="#cfccc4" />
  <path d="M40 560 H560 L500 470 H100 Z" fill={MARMER} stroke={INK} strokeWidth="6" />
  {[120, 260, 400].map((x) => <g key={x}><rect x={x} y="600" width="56" height="820" fill={MARMER} stroke={MARMER_D} strokeWidth="5" />{Array.from({length: 8}, (_, i) => <path key={i} d={`M${x + 4} ${640 + i * 100} q24 30 48 0`} stroke={MARMER_D} strokeWidth="3" fill="none" />)}<rect x={x - 8} y="1400" width="72" height="20" fill={MARMER_D} /><path d={`M${x + 40} 600 V1420`} stroke="#fff" strokeWidth="6" opacity={0.3 + 0.2 * Math.sin(f / 20 + x)} /></g>)}
  <rect x="200" y="1100" width="160" height="320" fill="#2a2420" stroke={MARMER_D} strokeWidth="6" />
  <rect x="190" y="700" width="200" height="200" fill="#1a1e26" stroke={MARMER_D} strokeWidth="8" />
  <rect x="80" y="960" width="460" height="26" fill={MARMER} />
  {/* sisi kanan: bata terbuka, lubang jendela tanpa kaca, besi beton mencuat */}
  <rect x="540" y="560" width="460" height="860" fill="url(#kb)" />
  <rect x="640" y="660" width="180" height="200" fill="#060606" stroke={SEMEN} strokeWidth="6" />
  <rect x="640" y="1110" width="180" height="250" fill="#060606" stroke={SEMEN} strokeWidth="6" />
  <rect x="540" y="960" width="460" height="26" fill={SEMEN} />
  {Array.from({length: 7}, (_, i) => <path key={i} d={`M${580 + i * 64} 560 l${Math.sin(i) * 10} -90`} stroke="#5a4a3a" strokeWidth="6" />)}
  <Perancah x={840} y={480} w={240} h={940} f={f} />
  {/* bohlam gantung di depan */}
  <path d="M600 470 L600 520" stroke="#1a1a1a" strokeWidth="4" />
  <Bohlam x={600} y0={520} L={420} ang={Math.sin(f / 22) * 6} on={lampu} />
  {/* halaman: pasir, karung semen, ember */}
  <path d="M0 1420 H1080 V1920 H0 Z" fill="#2a2824" />
  <path d="M480 1600 Q640 1380 820 1600 Z" fill={PASIR} stroke={INK} strokeWidth="6" />
  <path d="M520 1600 Q640 1440 780 1600" fill="#b8a070" opacity="0.4" />
  {[0, 1, 2].map((i) => <rect key={i} x={120 + i * 70} y={1520 - (i % 2) * 40} width="120" height="70" rx="14" fill="#c8c2b0" stroke={INK} strokeWidth="4" />)}
  <rect x="880" y="1520" width="80" height="80" fill={SEMEN} stroke={INK} strokeWidth="4" />
</g>;

const Kandang: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const m = pose ?? 'fasad';
  const T = f / Math.max(1, D);
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920"><Defs />{c}</svg>;
  const ayun = Math.sin(f / 22) * 6;

  if (m === 'fasad' || m === 'fasad_sepi' || m === 'gerbang_tutup' || m === 'ujung_jalan' || m === 'langit_atap') {
    const langit = <><rect width="1080" height="1920" fill={LANGIT} />{Array.from({length: 26}, (_, i) => <circle key={i} cx={(i * 197) % 1080} cy={(i * 131) % 700} r={1.5 + (i % 3)} fill="#e8f0ff" opacity={0.3 + 0.5 * Math.abs(Math.sin(f / 15 + i))} />)}<g filter="url(#kb-bl)">{[0, 1].map((i) => <ellipse key={i} cx={md(f * (0.8 + i * 0.4) + i * 600, 1700) - 300} cy={220 + i * 160} rx="300" ry="46" fill="#1c2638" />)}</g></>;
    if (m === 'langit_atap') return svg(<>
      {langit}
      <path d="M0 1200 H1080 V1920 H0 Z" fill={SEMEN_D} stroke={INK} strokeWidth="8" />
      {Array.from({length: 14}, (_, i) => <path key={i} d={`M${40 + i * 76} 1200 l${Math.sin(i) * 14} -${180 + (i % 3) * 60}`} stroke="#6a5a48" strokeWidth="8" />)}
      {Array.from({length: 4}, (_, i) => <path key={'k' + i} d={`M0 ${1260 + i * 30} H1080`} stroke="#4a4a46" strokeWidth="6" />)}
      <rect x="100" y="1300" width="260" height="20" fill="#5a4a3a" transform={`rotate(${Math.sin(f / 30) * 1} 230 1310)`} />
      <path d={`M700 1200 Q${740 + Math.sin(f / 8) * 20} 1100 ${720 + Math.sin(f / 6) * 30} 1000`} stroke="#c8c2b0" strokeWidth="10" fill="none" opacity="0.6" />
    </>);
    if (m === 'ujung_jalan') return svg(<>
      {langit}
      <g transform="translate(140 380) scale(0.75)"><Fasad f={f} lampu={0.8} /></g>
      <path d="M0 1460 H1080 V1920 H0 Z" fill="#1c1e22" />
      <path d="M540 1460 L300 1920 M540 1460 L780 1920" stroke="#3a3c40" strokeWidth="8" />
      {[0, 1].map((i) => <g key={i}><rect x={100 + i * 820} y="900" width="14" height="580" fill="#2a2c30" /><circle cx={107 + i * 820} cy="900" r="10" fill={BOHLAM} opacity={i ? 0.2 : 0.8} /></g>)}
      <rect width="1080" height="1920" fill="#000" opacity="0.3" />
    </>);
    return svg(<>
      {langit}
      <Fasad f={f} lampu={m === 'gerbang_tutup' ? 0.6 : 1} />
      {m === 'gerbang_tutup' && <g>
        <rect x="0" y="1180" width="1080" height="24" fill="#1a1a1a" />
        {Array.from({length: 22}, (_, i) => <rect key={i} x={10 + i * 50} y="1180" width="14" height="640" fill="#1a1a1a" stroke="#3a3a3a" strokeWidth="2" />)}
        <rect x="490" y="1400" width="100" height="70" rx="10" fill="#5a4a3a" stroke={INK} strokeWidth="4" transform={`rotate(${Math.sin(f / 14) * 4} 540 1400)`} />
      </g>}
      <Debu f={f} n={14} o={0.3} />
      {m === 'fasad_sepi' && <rect width="1080" height="1920" fill="#0a1424" opacity="0.25" />}
    </>);
  }

  if (m === 'dinding_basah' || m === 'godam' || m === 'bata_jatuh' || m === 'ruang_rahasia') {
    const crack = m === 'godam' ? ease(T * 1.5) : 0;
    const hitP = (f % 40) / 40;
    return svg(<>
      <rect width="1080" height="1920" fill="#2a2a28" />
      {m === 'ruang_rahasia' ? <>
        <rect width="1080" height="1920" fill="url(#kb)" />
        <rect width="1080" height="1920" fill="#000" opacity="0.4" />
        <path d="M260 560 L380 440 L560 480 L760 420 L860 620 L820 900 L880 1180 L700 1340 L420 1300 L240 1160 L280 880 Z" fill="#020202" stroke="#2a1a12" strokeWidth="20" />
        {Array.from({length: 5}, (_, i) => { const p = md(f / 60 + i / 5, 1); return <path key={i} d={`M${500 + i * 30} ${1100 - p * 700} q${40 * Math.sin(f / 10 + i)} -60 0 -120`} stroke="#c8c2b0" strokeWidth="14" fill="none" opacity={0.25 * (1 - p)} />; })}
        <g opacity={0.15 + 0.1 * Math.sin(f / 7)}><ellipse cx="560" cy="900" rx="160" ry="220" fill="#3a2a1a" /></g>
        {Array.from({length: 10}, (_, i) => <rect key={'b' + i} x={260 + (i * 61) % 580} y={1320 + (i % 3) * 40} width="70" height="30" fill={BATA} stroke={INK} strokeWidth="3" transform={`rotate(${i * 23} ${290 + (i * 61) % 580} ${1335 + (i % 3) * 40})`} />)}
      </> : <>
        <rect x="0" y="0" width="1080" height="1500" fill="#8a8a84" />
        {Array.from({length: 12}, (_, i) => <path key={i} d={`M${60 + i * 90} 0 v${400 + (i % 4) * 200 + Math.sin(f / 30 + i) * 10}`} stroke="#6a6a66" strokeWidth="10" opacity="0.4" />)}
        <rect x="0" y="1500" width="1080" height="420" fill={SEMEN_D} />
        {m === 'bata_jatuh' && <>
          <rect x="560" y="300" width="520" height="1200" fill="url(#kb)" />
          <path d="M560 300 L640 500 L580 760 L660 1000 L590 1300 L560 1500 Z" fill="#8a8a84" />
          {Array.from({length: 6}, (_, i) => { const p = md(f / 30 + i / 6, 1); const x = 640 + i * 60, y = 600 + p * 900; return <g key={i}><rect x={x} y={y} width="70" height="32" fill={BATA} stroke={INK} strokeWidth="3" transform={`rotate(${p * 200 + i * 30} ${x + 35} ${y + 16})`} />{p > 0.85 && <ellipse cx={x + 35} cy="1500" rx={40 + (p - 0.85) * 900} ry={20 + (p - 0.85) * 300} fill="#c8c2b0" opacity={0.5 * (1 - (p - 0.85) / 0.15)} filter="url(#kb-bl)" />}</g>; })}
        </>}
        {m === 'godam' && <>
          <g>{Array.from({length: 7}, (_, i) => { const a = i * 0.9 + 0.3; const L = 120 + crack * (260 + (i % 3) * 120); return <path key={i} d={`M540 900 l${Math.cos(a) * L * 0.5} ${Math.sin(a) * L * 0.5} l${Math.cos(a + 0.3) * L * 0.5} ${Math.sin(a + 0.3) * L * 0.5}`} stroke="#2a2a28" strokeWidth={10 - i * 0.6} fill="none" />; })}</g>
          <circle cx="540" cy="900" r={40 + crack * 60} fill="#3a3a36" />
          <g transform={`translate(0 0) rotate(${hitP < 0.25 ? -30 + hitP * 120 : -30 * Math.sin((hitP - 0.25) / 0.75 * Math.PI)} 1000 1500)`}>
            <rect x="560" y="820" width="220" height="150" rx="10" fill="#4a4a50" stroke={INK} strokeWidth="8" />
            <rect x="760" y="870" width="420" height="44" fill="#8a6a3a" stroke={INK} strokeWidth="6" transform="rotate(25 760 890)" />
          </g>
          {hitP < 0.3 && Array.from({length: 10}, (_, i) => <circle key={i} cx={540 + Math.cos(i) * (40 + hitP * 600)} cy={900 + Math.sin(i * 1.7) * (40 + hitP * 400)} r="8" fill="#c8c2b0" opacity={1 - hitP * 3} />)}
        </>}
      </>}
      <Bohlam x={m === 'ruang_rahasia' ? 900 : 760} y0={-20} L={260} ang={ayun} />
      <Debu f={f} />
    </>);
  }

  if (m === 'gerbang_pemilik') {
    const fade = 1 - ease((T - 0.45) / 0.4);
    return svg(<>
      <rect width="1080" height="1920" fill={LANGIT} />
      <rect x="0" y="600" width="1080" height="1320" fill="#141416" />
      <rect x="0" y="560" width="1080" height="40" fill="#1a1a1a" />
      {Array.from({length: 22}, (_, i) => <rect key={i} x={10 + i * 50} y="560" width="16" height="1360" fill="#1e1e20" stroke="#3a3a3c" strokeWidth="2" />)}
      <Bohlam x={860} y0={0} L={300} ang={ayun} />
      <g opacity={fade} transform="translate(480 1880)">
        <path d="M-90 0 L-60 -520 Q0 -600 60 -520 L90 0 Z" fill="#2e2c30" stroke="#c8b070" strokeWidth="5" />
        <ellipse cx="0" cy="-620" rx="70" ry="80" fill="#2e2c30" stroke="#c8b070" strokeWidth="5" />
        <path d="M-110 -660 H110 L80 -700 H-80 Z" fill="#2e2c30" stroke="#c8b070" strokeWidth="5" />
        <path d={`M-60 -500 L-120 ${-260 + Math.sin(f / 10) * 10} M60 -500 L120 -260`} stroke="#2e2c30" strokeWidth="50" strokeLinecap="round" />
      </g>
      <rect x="0" y="1400" width="1080" height="520" fill="#000" opacity={0.3 + (1 - fade) * 0.3} />
      <Debu f={f} n={10} o={0.3} />
    </>);
  }

  if (m === 'jam') {
    const pend = Math.sin(f / 9) * 18;
    return svg(<>
      <rect width="1080" height="1920" fill="#8a8a84" /><rect width="1080" height="1920" fill="#000" opacity="0.45" />
      <rect x="300" y="300" width="480" height="1300" rx="40" fill="#4a3424" stroke={INK} strokeWidth="10" />
      <circle cx="540" cy="620" r="200" fill="#e8dcc0" stroke="#2a1e14" strokeWidth="14" />
      {Array.from({length: 12}, (_, i) => { const a = i * Math.PI / 6; return <path key={i} d={`M${540 + Math.sin(a) * 170} ${620 - Math.cos(a) * 170} L${540 + Math.sin(a) * 190} ${620 - Math.cos(a) * 190}`} stroke="#2a1e14" strokeWidth="8" />; })}
      <path d={`M540 620 L${540 + Math.sin(-Math.PI / 6 - 0.02) * 100} ${620 - Math.cos(-Math.PI / 6) * 100}`} stroke="#1a120a" strokeWidth="14" strokeLinecap="round" />
      <path d="M540 620 L540 450" stroke="#1a120a" strokeWidth="9" strokeLinecap="round" />
      <path d={`M540 620 L${540 + Math.sin(f / 30 * Math.PI / 30 * 6) * 160} ${620 - Math.cos(f / 30 * Math.PI / 30 * 6) * 160}`} stroke="#8a1a1a" strokeWidth="4" />
      <g transform={`rotate(${pend} 540 860)`}><path d="M540 860 V1380" stroke="#b08a3a" strokeWidth="8" /><circle cx="540" cy="1400" r="60" fill="#c89a4a" stroke={INK} strokeWidth="6" /></g>
      <rect x="320" y="840" width="440" height="700" fill="none" stroke="#2a1e14" strokeWidth="8" />
      {Array.from({length: 40}, (_, i) => <circle key={i} cx={320 + (i * 97) % 440} cy={320 + (i * 131) % 1260} r={2 + (i % 3)} fill="#c8c2b0" opacity="0.35" />)}
      <ellipse cx="900" cy="200" rx="500" ry="500" fill={BOHLAM} opacity="0.08" />
    </>);
  }

  if (m === 'lantai2' || m === 'lantai_bulan' || m === 'bohlam_atas') {
    if (m === 'bohlam_atas') {
      const bx = 540 + Math.sin(f / 18) * 200, by = 900 + Math.cos(f / 25) * 60;
      return svg(<>
        <rect width="1080" height="1920" fill={SEMEN_D} />
        {Array.from({length: 40}, (_, i) => <rect key={i} x={(i * 173) % 1080} y={(i * 311) % 1920} width={40 + (i % 3) * 30} height="24" fill={i % 2 ? '#c8c2b8' : '#8a8478'} transform={`rotate(${i * 37} ${(i * 173) % 1080} ${(i * 311) % 1920})`} opacity="0.6" />)}
        <ellipse cx={bx} cy={by} rx="420" ry="380" fill={BOHLAM} opacity="0.2" /><ellipse cx={bx} cy={by} rx="200" ry="180" fill={BOHLAM} opacity="0.15" />
        <circle cx={bx} cy={by} r="40" fill="#fff4c8" /><circle cx={bx} cy={by} r="16" fill="#3a3a38" />
        <path d={`M${bx} ${by} L540 -40`} stroke="#1a1a1a" strokeWidth="3" />
        <rect width="1080" height="1920" fill="#000" opacity="0.15" />
      </>);
    }
    const bulan = m === 'lantai_bulan';
    return svg(<>
      <rect width="1080" height="1920" fill={LANGIT} />
      {bulan && <><circle cx="820" cy="300" r="60" fill="#e8ecf0" opacity="0.85" /><circle cx="820" cy="300" r="220" fill="#c8d4e8" opacity="0.07" /></>}
      <rect x="0" y="560" width="1080" height="70" fill={SEMEN} />
      {[100, 520, 940].map((x) => <rect key={x} x={x - 30} y="0" width="60" height="1180" fill={SEMEN} stroke={INK} strokeWidth="5" />)}
      {[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M${90 + i * 220} 560 l${Math.sin(i) * 10} -120`} stroke="#5a4a3a" strokeWidth="6" />)}
      <rect x="0" y="1180" width="1080" height="740" fill="#4a4a46" />
      <rect x="150" y="620" width="300" height="560" fill="url(#kb)" />
      <path d="M260 780 L330 700 L420 760 L410 900 L300 920 Z" fill="#020202" />
      {Array.from({length: 30}, (_, i) => <rect key={i} x={(i * 137) % 1080} y={1220 + (i * 61) % 650} width={30 + (i % 3) * 20} height="16" fill={i % 2 ? '#c8c2b8' : '#e0dcd0'} transform={`rotate(${i * 31} ${(i * 137) % 1080} ${1220 + (i * 61) % 650})`} opacity="0.7" />)}
      {!bulan && <Bohlam x={700} y0={0} L={480} ang={ayun} />}
      {bulan && <path d="M820 300 L200 1920 H1080 V900 Z" fill="#c8d4e8" opacity="0.05" />}
      <rect width="1080" height="1920" fill="#000" opacity={bulan ? 0.3 : 0.15} />
      <Debu f={f} n={20} o={0.4} />
    </>);
  }

  if (m === 'ember') {
    const rip = (f % 40) / 40;
    return svg(<>
      <rect width="1080" height="1920" fill={SEMEN_D} />
      <Bohlam x={900} y0={-20} L={220} ang={ayun} />
      <path d="M260 900 L320 1500 H760 L820 900 Z" fill="#2a2a2c" stroke={INK} strokeWidth="10" />
      <ellipse cx="540" cy="900" rx="280" ry="70" fill="#5a5a56" stroke={INK} strokeWidth="10" />
      <ellipse cx="540" cy="910" rx="250" ry="56" fill="#7a7a74" />
      {[0, 1, 2].map((i) => { const p = md(rip + i / 3, 1); return <ellipse key={i} cx="560" cy="910" rx={30 + p * 220} ry={8 + p * 48} fill="none" stroke="#9a9a94" strokeWidth="4" opacity={1 - p} />; })}
      <g transform={`rotate(${-20 + Math.sin(f / 10) * 2} 680 900)`}><path d="M620 880 L740 880 L760 980 L600 980 Z" fill="#8a8a8e" stroke={INK} strokeWidth="6" /><rect x="670" y="700" width="24" height="190" fill="#5a3a20" stroke={INK} strokeWidth="4" /></g>
      <path d="M260 900 Q540 700 820 900" stroke="#3a3a3a" strokeWidth="10" fill="none" />
      <rect x="0" y="1500" width="1080" height="420" fill="#4a4a46" />
      <Debu f={f} n={14} o={0.35} />
    </>);
  }

  if (m === 'perancah' || m === 'perancah_dekat' || m === 'tiang_bambu' || m === 'jendela_mata') {
    if (m === 'tiang_bambu') return svg(<>
      <rect width="1080" height="1920" fill="url(#kb)" /><rect width="1080" height="1920" fill="#000" opacity="0.55" />
      <g transform={`translate(${Math.sin(f * 1.7) * (T > 0.3 ? 3 : 0)} 0)`}><rect x="470" y="-20" width="70" height="1960" fill={BAMBU} stroke={INK} strokeWidth="6" />{[300, 900, 1500].map((y) => <rect key={y} x="460" y={y} width="90" height="18" fill={BAMBU_D} />)}</g>
      <rect x="0" y="1100" width="1080" height="20" fill={BAMBU_D} />
    </>);
    if (m === 'jendela_mata') {
      const blink = md(f, 80) < 4;
      return svg(<>
        <rect width="1080" height="1920" fill="url(#kb)" /><rect width="1080" height="1920" fill="#000" opacity="0.45" />
        <rect x="220" y="520" width="640" height="760" fill="#030303" stroke={SEMEN} strokeWidth="22" />
        <g opacity={blink ? 0 : ease(T * 3)}>
          <ellipse cx="460" cy="880" rx="80" ry="34" fill="#ff2a1a" opacity="0.35" /><ellipse cx="620" cy="880" rx="80" ry="34" fill="#ff2a1a" opacity="0.35" />
          <ellipse cx={460 + Math.sin(f / 18) * 8} cy="880" rx="26" ry="12" fill="#ff5a3a" /><ellipse cx={620 + Math.sin(f / 18) * 8} cy="880" rx="26" ry="12" fill="#ff5a3a" />
        </g>
        <Perancah x={860} y={300} w={220} h={1400} f={f} />
      </>);
    }
    return svg(<>
      <rect width="1080" height="1920" fill={LANGIT} />
      <rect x="0" y={m === 'perancah' ? 200 : 0} width="1080" height="1920" fill="url(#kb)" />
      <rect width="1080" height="1920" fill="#000" opacity="0.45" />
      <rect x="200" y={m === 'perancah' ? 500 : 300} width="260" height="380" fill="#030303" stroke={SEMEN} strokeWidth="10" />
      <Perancah x={m === 'perancah' ? 380 : 120} y={m === 'perancah' ? 100 : 0} w={m === 'perancah' ? 700 : 900} h={1900} f={f} s={m === 'perancah' ? 1 : 1.6} />
      {m === 'perancah_dekat' && <rect x="0" y="1560" width="1080" height="40" fill="#6a5030" stroke={INK} strokeWidth="6" />}
      <Bohlam x={100} y0={-20} L={m === 'perancah' ? 600 : 260} ang={ayun} on={0.7} />
    </>);
  }

  if (m === 'pasir' || m === 'pasir_lebar' || m === 'gelap_bohlam' || m === 'karung' || m === 'amplop') {
    if (m === 'gelap_bohlam') return svg(<><rect width="1080" height="1920" fill="#0a0a08" /><Bohlam x={540} y0={-40} L={120} ang={ayun} /><Debu f={f} n={14} o={0.4} /></>);
    if (m === 'karung' || m === 'amplop') return svg(<>
      <rect width="1080" height="1920" fill="#2a2a28" />
      <rect x="0" y="0" width="1080" height="1100" fill="url(#kb)" /><rect width="1080" height="1100" fill="#000" opacity="0.4" />
      {m === 'karung' && <path d="M600 300 L700 500 L640 800 L760 1100 H1080 V300 Z" fill="#8a8a84" />}
      <Bohlam x={900} y0={-20} L={260} ang={ayun} />
      {Array.from({length: m === 'amplop' ? 3 : 8}, (_, i) => <g key={i}><rect x={m === 'amplop' ? 260 + i * 200 : 80 + (i % 4) * 230} y={m === 'amplop' ? 1200 : 1200 + Math.floor(i / 4) * 170} width="220" height="160" rx="26" fill="#c8c2b0" stroke={INK} strokeWidth="6" /><path d={`M${(m === 'amplop' ? 260 + i * 200 : 80 + (i % 4) * 230) + 20} ${(m === 'amplop' ? 1200 : 1200 + Math.floor(i / 4) * 170) + 60} h180`} stroke="#8a8270" strokeWidth="8" /></g>)}
      <rect x="0" y="1540" width="1080" height="380" fill={SEMEN_D} />
      {m === 'amplop' && <g transform={`translate(560 1170) rotate(${-6 + Math.sin(f / 7) * 2})`}>
        <rect x="-170" y="-100" width="340" height="200" fill="#f0ece2" stroke={INK} strokeWidth="6" />
        <path d={`M-170 -100 L0 ${10 + Math.sin(f / 5) * 8} L170 -100`} stroke="#b8b0a0" strokeWidth="6" fill="none" />
        {Array.from({length: 12}, (_, i) => <circle key={i} cx={-150 + (i * 37) % 300} cy={-80 + (i * 53) % 160} r="5" fill="#8a8478" opacity="0.6" />)}
      </g>}
      <Debu f={f} n={16} o={0.4} />
    </>);
    return svg(<>
      <rect width="1080" height="1920" fill="#141412" />
      <rect x="0" y="0" width="1080" height="1100" fill="url(#kb)" /><rect width="1080" height="1100" fill="#000" opacity="0.55" />
      <rect x="0" y="1100" width="1080" height="820" fill="#2a2824" />
      <path d={m === 'pasir' ? 'M60 1700 Q540 1100 1020 1700 Z' : 'M120 1560 Q420 1240 720 1560 Z'} fill={PASIR} stroke={INK} strokeWidth="8" />
      {Array.from({length: 30}, (_, i) => <circle key={i} cx={(m === 'pasir' ? 200 : 200) + (i * 97) % (m === 'pasir' ? 700 : 480)} cy={(m === 'pasir' ? 1400 : 1420) + (i * 31) % 260} r="4" fill="#c8b080" opacity="0.6" />)}
      {m === 'pasir' && Array.from({length: 6}, (_, i) => { const p = md(f / 20 + i / 6, 1); return <circle key={'g' + i} cx={400 + i * 60} cy={1200 + p * 300} r="5" fill="#b8a070" opacity={1 - p} />; })}
      <path d="M760 1180 V560 M760 1180 L1080 1080" stroke="#3a3a38" strokeWidth="14" />
      <Bohlam x={m === 'pasir' ? 540 : 420} y0={-20} L={m === 'pasir' ? 600 : 520} ang={ayun} />
    </>);
  }

  if (m === 'bohlam_padam') {
    const on = T < 0.6 ? 1 : T < 0.65 ? 0.1 : T < 0.7 ? 1 : T < 0.75 ? 0.2 : T < 0.8 ? 0.9 : 0;
    return svg(<><rect width="1080" height="1920" fill="#0a0a08" /><Bohlam x={540} y0={-20} L={720} ang={ayun * 0.5} on={on} s={2.4} /></>);
  }

  return svg(<rect width="1080" height="1920" fill="#000" />);
};
export default Kandang;
