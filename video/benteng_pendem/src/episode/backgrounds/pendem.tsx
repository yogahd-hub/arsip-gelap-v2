import React from 'react';
import type {AssetProps} from '../../engine/types';

// Benteng Pendem Cilacap: benteng bata tua setengah terkubur, lorong beton lembap, barak, penjara, lumut hijau pantai.
// Warna: abu-abu beton lembap + hijau lumut. SEMUA pose bergerak (langkah, tetesan, debu melayang, senter, rumput, air).
const INK = '#050606';
const BT = '#6a6e6a', BT_D = '#3c403e', BT_L = '#8a8e88', BATA = '#7a5a4e', BATA_D = '#4e3a32', LM = '#4e8a3e', LM_D = '#2c5a28', LANTAI = '#2a2e2c', AIR = '#9ab8c8';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const md = (a: number, b: number) => ((a % b) + b) % b;

const Blur = ({id, s}: {id: string; s: number}) => <defs><filter id={id} x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation={s} /></filter></defs>;
const Kabut: React.FC<{y: number; f: number; o?: number}> = ({y, f, o = 0.25}) => (
  <g opacity={o} filter="url(#pd-kb)"><Blur id="pd-kb" s={40} />
    <ellipse cx={540 + Math.sin(f / 40) * 90} cy={y} rx="720" ry="100" fill="#9aa8a0" />
    <ellipse cx={420 - Math.sin(f / 29) * 80} cy={y + 140} rx="620" ry="80" fill="#9aa8a0" opacity="0.8" />
  </g>
);
// debu melayang di sorot cahaya
const Debu: React.FC<{f: number; n?: number; o?: number}> = ({f, n = 26, o = 0.6}) => <g>
  {Array.from({length: n}, (_, i) => <circle key={i} cx={md(i * 191 + Math.sin(f / 30 + i) * 40 + f * 0.6, 1080)} cy={md(i * 277 - f * (0.8 + (i % 3) * 0.4), 1920)} r={2 + (i % 3)} fill="#e8eee0" opacity={o * (0.4 + 0.6 * Math.abs(Math.sin(f / 20 + i)))} />)}
</g>;
// dinding bata tua dengan lumut dan noda
const Bata: React.FC<{f: number; bh?: number; y0?: number; h?: number; moss?: number}> = ({f, bh = 70, y0 = 0, h = 1920, moss = 1}) => {
  const bw = bh * 2.2; const rows = Math.ceil(h / bh) + 1;
  return <g>
    <rect x="0" y={y0} width="1080" height={h} fill={BATA_D} />
    {Array.from({length: rows}, (_, r) => Array.from({length: Math.ceil(1080 / bw) + 2}, (_, c) => {
      const sh = (c * 5 + r * 3) % 4;
      return <rect key={r + '-' + c} x={c * bw - (r % 2 ? bw / 2 : 0)} y={y0 + r * bh} width={bw - 6} height={bh - 6} fill={[BATA, '#6a4c42', BATA_D, '#82645a'][sh]} />;
    }))}
    {moss > 0 && Array.from({length: 16}, (_, i) => <ellipse key={'m' + i} cx={(i * 211) % 1080} cy={y0 + ((i * 337) % h)} rx={60 + (i % 4) * 30} ry={30 + (i % 3) * 14} fill={i % 2 ? LM : LM_D} opacity={0.75 * moss} />)}
    {Array.from({length: 6}, (_, i) => <path key={'n' + i} d={`M${(i * 181 + 60) % 1080} ${y0} q${Math.sin(i) * 20} ${h * 0.4} 0 ${h * 0.7}`} stroke="#1e1a16" strokeWidth={20 + (i % 3) * 10} opacity="0.35" />)}
  </g>;
};
// lorong melengkung perspektif, cincin bergerak (speed>0 mendekat)
const Lorong: React.FC<{f: number; speed?: number; vy?: number; light?: string; lr?: number; bob?: number}> = ({f, speed = 0, vy = 880, light = '#a8c8e0', lr = 70, bob = 0}) => {
  const N = 9;
  return <g transform={`translate(0 ${bob})`}>
    <rect width="1080" height="1920" fill={BT_D} />
    <ellipse cx="540" cy={vy} rx={lr} ry={lr * 1.3} fill={light} opacity="0.85" />
    <ellipse cx="540" cy={vy} rx={lr * 3} ry={lr * 3.6} fill={light} opacity="0.12" />
    {Array.from({length: N}, (_, i) => {
      const k = md(i / N + f * speed, 1); const s = 0.08 + k * k * 1.7; const w = 860 * s, top = vy - 520 * s, bot = vy + 600 * s;
      return {k, el: <path key={i} d={`M${540 - w / 2} ${bot} V${top + w / 2} A${w / 2} ${w / 2} 0 0 1 ${540 + w / 2} ${top + w / 2} V${bot}`} fill="none" stroke={k > 0.5 ? BT_L : BT} strokeWidth={6 + 40 * k} opacity={0.3 + 0.6 * k} />};
    }).sort((a, b) => a.k - b.k).map((o) => o.el)}
    {Array.from({length: 7}, (_, i) => { const k = md(i / 7 + f * speed * 1.3, 1); return <ellipse key={'m' + i} cx={540 + (i % 2 ? 1 : -1) * (60 + 470 * k * k)} cy={vy - 100 - 300 * k * k} rx={20 + 90 * k} ry={10 + 40 * k} fill={LM} opacity={0.3 + 0.5 * k} />; })}
    <path d={`M0 1920 L500 ${vy + 90} H580 L1080 1920 Z`} fill={LANTAI} />
    {Array.from({length: 9}, (_, i) => { const k = md(i / 9 + f * speed * 1.5, 1); const y = vy + 90 + (1920 - vy - 90) * k * k; return <ellipse key={'g' + i} cx={540 + Math.sin(i * 2.1) * 260 * k} cy={y} rx={30 + 200 * k} ry={6 + 30 * k} fill={AIR} opacity={0.15 + 0.2 * k} />; })}
  </g>;
};
// pengunjung kecil berjalan (rombongan), kaki berayun
const Jalan: React.FC<{x: number; y: number; s: number; f: number; c: string; ph: number}> = ({x, y, s, f, c, ph}) => {
  const a = Math.sin(f / 5 + ph) * 18;
  return <g transform={`translate(${x} ${y}) scale(${s})`}>
    <path d={`M0 -90 L${-a * 0.6} 0`} stroke="#22262a" strokeWidth="16" strokeLinecap="round" />
    <path d={`M0 -90 L${a * 0.6} 0`} stroke="#22262a" strokeWidth="16" strokeLinecap="round" />
    <rect x="-24" y="-190" width="48" height="110" rx="18" fill={c} stroke={INK} strokeWidth="4" />
    <path d={`M-20 -170 L${-34 + a * 0.4} -100 M20 -170 L${34 - a * 0.4} -100`} stroke={c} strokeWidth="14" strokeLinecap="round" />
    <circle cx="0" cy="-214" r="24" fill="#b07a52" stroke={INK} strokeWidth="4" />
    <path d="M-26 -222 Q0 -250 26 -222 Z" fill="#1a1a1a" />
  </g>;
};

const Pendem: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const m = pose ?? 'gerbang';
  const T = f / Math.max(1, D);
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920">{c}</svg>;
  const step = Math.abs(Math.sin(f / 6)) * 16;

  if (m === 'gerbang') {
    return svg(<>
      <defs><linearGradient id="pd-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#8ab4c8" /><stop offset="1" stopColor="#d8d0a8" /></linearGradient></defs>
      <rect width="1080" height="1920" fill="url(#pd-sky)" />
      {/* pohon pantai bergoyang */}
      {[0, 1, 2, 3].map((i) => <g key={i} transform={`rotate(${Math.sin(f / 25 + i) * 2} ${100 + i * 290} 1300)`}>
        <rect x={80 + i * 290} y="300" width="40" height="1000" fill="#5a4636" />
        <ellipse cx={100 + i * 290} cy="320" rx="230" ry="150" fill={i % 2 ? '#3e7a34' : '#2e6228'} stroke={INK} strokeWidth="5" />
      </g>)}
      {/* gundukan benteng tertutup rumput */}
      <path d="M-60 1000 Q540 700 1140 1000 V1920 H-60 Z" fill="#4e7a3a" stroke={INK} strokeWidth="8" />
      <path d="M180 1500 V1060 Q180 900 340 880 H740 Q900 900 900 1060 V1500 Z" fill={BATA} stroke={INK} strokeWidth="10" />
      {Array.from({length: 9}, (_, r) => <path key={r} d={`M190 ${940 + r * 60} H890`} stroke={BATA_D} strokeWidth="5" />)}
      <path d="M380 1500 V1140 A160 160 0 0 1 700 1140 V1500 Z" fill="#0c0e0e" stroke={INK} strokeWidth="10" />
      {Array.from({length: 10}, (_, i) => <ellipse key={'l' + i} cx={200 + (i * 97) % 700} cy={900 + (i * 61) % 560} rx={40 + (i % 3) * 20} ry="22" fill={LM} opacity="0.85" />)}
      {[0, 1, 2].map((i) => <path key={'r' + i} d={`M${260 + i * 260} 880 q${Math.sin(f / 18 + i) * 14} 120 0 ${200 + i * 40}`} stroke={LM_D} strokeWidth="10" fill="none" />)}
      <path d="M0 1500 H1080 V1920 H0 Z" fill="#8a8466" />
      {/* rombongan berjalan masuk gerbang */}
      {[0, 1, 2, 3].map((i) => { const p = clamp(T * 1.2 - i * 0.12); const y = 1880 - p * 360; const s = 1.5 - p * 0.9; const x = 540 + (i - 1.5) * 90 * (1 - p * 0.7); return p < 0.98 ? <Jalan key={'j' + i} x={x} y={y} s={s} f={f} c={['#c84a3a', '#3a7ac8', '#e8c04a', '#e8e8e0'][i]} ph={i} /> : null; })}
      {Array.from({length: 30}, (_, i) => <path key={'g' + i} d={`M${i * 37} 1920 q${Math.sin(f / 10 + i) * 12} -60 ${Math.sin(f / 10 + i) * 20} -${100 + (i % 4) * 30}`} stroke={i % 2 ? '#5a8a3e' : '#3e6a2e'} strokeWidth="8" fill="none" />)}
    </>);
  }

  if (m === 'lorong_masuk') return svg(<><Lorong f={f} speed={0.005} bob={step} light="#f0e8c0" lr={80} /><Debu f={f} /><Kabut y={1300} f={f} o={0.2} /></>);
  if (m === 'pov_cepat') return svg(<><Lorong f={f} speed={0.011} bob={step * 1.6} light="#9ac8f0" lr={45 - ease(T) * 20} /><Kabut y={1200} f={f} o={0.25} /></>);
  if (m === 'pintu_lengkung') return svg(<>
    <Lorong f={f} speed={0} vy={860} light="#6a8aa0" lr={36} />
    <Debu f={f} n={16} o={0.4} />
    {/* bingkai pintu lengkung di depan (gelap) */}
    <path d="M0 0 H1080 V1920 H0 Z M200 1920 V700 A340 340 0 0 1 880 700 V1920 Z" fillRule="evenodd" fill="#141614" />
    <path d="M200 1920 V700 A340 340 0 0 1 880 700 V1920" fill="none" stroke={BT} strokeWidth="18" />
    {Array.from({length: 8}, (_, i) => <rect key={i} x={i % 2 ? 900 : 30} y={200 + i * 210} width="150" height="80" fill={BATA_D} opacity="0.7" />)}
  </>);

  if (m === 'tetes') {
    const P = 42; const p = md(f, P) / P;
    return svg(<>
      <rect width="1080" height="1920" fill="#1a1e1c" />
      <path d="M0 0 H1080 V460 Q820 540 540 480 Q280 540 0 460 Z" fill={BT} stroke={INK} strokeWidth="8" />
      {Array.from({length: 7}, (_, i) => <path key={i} d={`M${60 + i * 150} 0 l${40 - i * 10} ${360 + (i % 3) * 60}`} stroke={BT_D} strokeWidth="7" />)}
      {Array.from({length: 5}, (_, i) => <path key={'s' + i} d={`M${100 + i * 200} 440 v${60 + i * 12}`} stroke="#c8d8d0" strokeWidth="10" strokeLinecap="round" opacity="0.6" />)}
      <ellipse cx="540" cy={490 + (p < 0.4 ? p * 40 : 16)} rx="16" ry={p < 0.4 ? 14 + p * 20 : 20} fill={AIR} />
      {p >= 0.4 && p < 0.85 && <ellipse cx="540" cy={500 + ((p - 0.4) / 0.45) * 900} rx="14" ry="22" fill={AIR} />}
      <rect x="0" y="1400" width="1080" height="520" fill={LANTAI} />
      <ellipse cx="540" cy="1420" rx="260" ry="34" fill="#3a4a50" />
      {p >= 0.85 && <g opacity={1 - (p - 0.85) / 0.15}>
        <ellipse cx="540" cy="1420" rx={20 + (p - 0.85) * 1200} ry={6 + (p - 0.85) * 160} fill="none" stroke={AIR} strokeWidth="5" />
        {[-1, 1].map((d) => <circle key={d} cx={540 + d * (p - 0.85) * 700} cy={1400 - (p - 0.85) * 500} r="7" fill={AIR} />)}
      </g>}
      <Kabut y={1000} f={f} o={0.18} />
    </>);
  }

  if (m === 'barak' || m === 'penjara') {
    const flick = Math.floor(f / 6) % 11 === 0 ? 0.3 : 1;
    return svg(<>
      <rect width="1080" height="1920" fill={BT_D} />
      <path d="M0 0 H1080 L700 640 H380 Z" fill="#2e3230" />
      <path d="M0 1920 H1080 L700 1160 H380 Z" fill={LANTAI} />
      <path d="M0 0 L380 640 V1160 L0 1920 Z" fill={BT} /><path d="M1080 0 L700 640 V1160 L1080 1920 Z" fill="#5a5e5a" />
      <rect x="380" y="640" width="320" height="520" fill="#181a18" />
      {[0, 1, 2, 3].map((i) => { const k = 1 - i * 0.22; const h = 520 + 900 * k * 0.6, w = 150 * k; return [-1, 1].map((sd) => {
        const x = sd < 0 ? 380 - 340 * k : 700 + 340 * k - w; const y = 1160 + 600 * k * 0.6 - h * 0.62;
        return m === 'barak'
          ? <path key={i + '' + sd} d={`M${x} ${y + h * 0.6} V${y + w / 2} A${w / 2} ${w / 2} 0 0 1 ${x + w} ${y + w / 2} V${y + h * 0.6} Z`} fill="#0c0e0c" stroke={BT_L} strokeWidth={5 * k + 2} />
          : <g key={i + '' + sd}><rect x={x} y={y} width={w} height={h * 0.6} fill="#0c0e0c" />{Array.from({length: 6}, (_, b) => <rect key={b} x={x + b * w / 6} y={y} width={w * 0.06} height={h * 0.6} fill="#6a4a36" />)}<rect x={x} y={y + h * 0.1} width={w} height={w * 0.08} fill="#6a4a36" /></g>;
      }); })}
      <rect x="500" y="40" width="80" height="20" fill="#f0e8c0" opacity={flick} />
      <path d="M540 60 L240 1700 H840 Z" fill="#f0e8c0" opacity={0.07 * flick} />
      <Debu f={f} n={30} o={0.5 * flick} />
      {Array.from({length: 4}, (_, i) => <ellipse key={i} cx={300 + i * 160} cy={1650 + (i % 2) * 90} rx={70 + Math.sin(f / 10 + i) * 8} ry="12" fill={AIR} opacity="0.18" />)}
      <rect width="1080" height="1920" fill="#000" opacity={flick < 1 ? 0.4 : 0} />
    </>);
  }

  if (m === 'genangan' || m === 'lorong_jauh') {
    return svg(<>
      <rect width="1080" height="1920" fill="#202422" />
      <rect x="280" y="0" width="520" height="1920" fill={LANTAI} />
      {Array.from({length: 16}, (_, i) => <rect key={i} x="280" y={md(i * 130 + f * (m === 'genangan' ? 1.5 : 0), 2080) - 130} width="520" height="8" fill="#1a1e1c" />)}
      <rect x="0" y="0" width="280" height="1920" fill={BT} /><rect x="800" y="0" width="280" height="1920" fill={BT} />
      {Array.from({length: 12}, (_, i) => <ellipse key={'m' + i} cx={i % 2 ? 860 : 220} cy={(i * 163) % 1920} rx="70" ry="30" fill={LM} opacity="0.7" />)}
      {m === 'genangan' && <>
        <rect x="280" y="0" width="520" height="1920" fill={AIR} opacity="0.12" />
        <rect x="480" y="0" width="120" height="1920" fill="#e0f0f8" opacity={0.12 + 0.05 * Math.sin(f / 8)} />
        {Array.from({length: 4}, (_, i) => { const p = md(f / 50 + i / 4, 1); return <ellipse key={'r' + i} cx={420 + i * 80} cy={500 + i * 330} rx={10 + p * 160} ry={4 + p * 60} fill="none" stroke={AIR} strokeWidth="4" opacity={0.6 * (1 - p)} />; })}
      </>}
      {m === 'lorong_jauh' && <>
        <rect width="1080" height="1920" fill="#000" opacity="0.45" />
        <rect x="500" y="80" width="80" height="60" fill="#e8f0f8" opacity={0.9 - ease(T) * 0.4} />
        <ellipse cx="540" cy="110" rx="220" ry="120" fill="#e8f0f8" opacity={0.15 - ease(T) * 0.08} />
        <path d="M500 140 L380 1920 H700 L580 140 Z" fill="#e8f0f8" opacity="0.04" />
      </>}
      <Kabut y={1100} f={f} o={0.2} />
    </>);
  }

  if (m === 'ruang_gelap') return svg(<>
    <Bata f={f} bh={90} moss={0.5} />
    <rect width="1080" height="1920" fill="#000" opacity="0.62" />
    <rect x="0" y="1460" width="1080" height="460" fill="#141614" />
    <ellipse cx="540" cy="1000" rx="340" ry="600" fill="#9ac8f0" opacity={0.06 + 0.02 * Math.sin(f / 4)} />
    <Debu f={f} n={18} o={0.35} />
  </>);

  if (m === 'layar_foto' || m === 'hp_tangan') {
    const vib = m === 'hp_tangan' ? Math.sin(f * 2.4) * (Math.floor(f / 20) % 2 ? 6 : 0) : 0;
    const ghost = m === 'layar_foto' && T > 0.55 && T < 0.62;
    return svg(<>
      <rect width="1080" height="1920" fill="#0c0e0e" />
      <ellipse cx="540" cy="900" rx="500" ry="700" fill="#9ac8f0" opacity="0.07" />
      <g transform={`translate(${vib} 0) rotate(-4 540 960)`}>
        <rect x="290" y="420" width="500" height="980" rx="56" fill="#0a0a0c" stroke="#3a3e44" strokeWidth="12" />
        <clipPath id="pd-ly"><rect x="312" y="450" width="456" height="920" rx="40" /></clipPath>
        <g clipPath="url(#pd-ly)">
          {m === 'layar_foto' ? <g filter="url(#pd-bl)"><Blur id="pd-bl" s={4} />
            <rect x="312" y="450" width="456" height="920" fill="#3a3e3c" />
            <path d="M312 450 L470 800 V1100 L312 1370 Z" fill="#5a5e58" /><path d="M768 450 L610 800 V1100 L768 1370 Z" fill="#4a4e48" />
            <rect x="470" y="800" width="140" height="300" fill="#121412" />
            <path d="M312 1370 L470 1100 H610 L768 1370 Z" fill="#2a2e2c" />
            {ghost && <path d="M528 900 Q540 860 552 900 L560 1090 H520 Z" fill="#e0e4e0" opacity="0.7" />}
          </g> : <>
            <rect x="312" y="450" width="456" height="920" fill="#141a22" opacity={0.7 + 0.2 * Math.sin(f / 3)} />
            <text x="540" y="520" fontSize="34" fill="#7a8aa0" textAnchor="middle" fontFamily="sans-serif">16.42</text>
            <text x="540" y="900" fontSize="40" fill="#5a6a80" textAnchor="middle" fontFamily="sans-serif">Senter aktif</text>
          </>}
          {m === 'layar_foto' && <>
            <circle cx="540" cy="1300" r="46" fill="none" stroke="#fff" strokeWidth="8" />
            <rect x="330" y="470" width="120" height="30" rx="6" fill="#000" opacity="0.4" />
            <text x="345" y="494" fontSize="22" fill="#fff" fontFamily="sans-serif">FOTO</text>
          </>}
        </g>
        {m === 'hp_tangan' && <g>
          <path d="M230 1500 Q250 1100 330 1000 L380 1040 Q330 1200 360 1500 Z" fill="#b07a52" stroke={INK} strokeWidth="8" />
          {[0, 1, 2].map((i) => <ellipse key={i} cx="780" cy={760 + i * 120} rx="48" ry="40" fill="#b07a52" stroke={INK} strokeWidth="7" />)}
          <path d="M600 1600 Q700 1400 760 1320 L860 1360 Q820 1500 820 1700 Z" fill="#b07a52" stroke={INK} strokeWidth="8" />
        </g>}
      </g>
      {m === 'layar_foto' && <path d="M200 1920 Q260 1500 330 1380 L420 1420 Q380 1600 420 1920 Z" fill="#b07a52" stroke={INK} strokeWidth="8" />}
    </>);
  }

  if (m === 'sepatu') {
    const P = 36; const p = md(f, P) / P; const left = Math.floor(f / P) % 2 === 0;
    const down = p < 0.35 ? 1 - p / 0.35 : 0; const splash = p >= 0.35 && p < 0.8 ? (p - 0.35) / 0.45 : -1;
    return svg(<>
      <rect width="1080" height="1920" fill="#1a1e1c" />
      <rect x="0" y="1000" width="1080" height="920" fill={LANTAI} />
      {Array.from({length: 8}, (_, i) => <path key={i} d={`M0 ${1060 + i * 110} H1080`} stroke="#1a1e1c" strokeWidth="6" />)}
      <ellipse cx="540" cy="1380" rx="400" ry="90" fill="#3a4a52" opacity="0.8" />
      <ellipse cx="540" cy="1380" rx="400" ry="90" fill={AIR} opacity="0.15" />
      {splash >= 0 && <g opacity={1 - splash}>
        <ellipse cx="540" cy="1380" rx={100 + splash * 360} ry={20 + splash * 70} fill="none" stroke={AIR} strokeWidth="6" />
        {Array.from({length: 9}, (_, i) => <circle key={i} cx={540 + Math.cos(i * 0.7 + 3.3) * splash * 420} cy={1360 - Math.sin(i * 0.7 + 0.3) * splash * 300 + splash * splash * 260} r="9" fill={AIR} />)}
      </g>}
      <g transform={`translate(${left ? -60 : 60} ${-down * 420})`}>
        <path d="M420 1060 L430 1300 Q440 1360 520 1370 H720 Q760 1360 740 1320 Q680 1290 640 1280 L630 1060 Z" fill="#2a3a5a" stroke={INK} strokeWidth="8" />
        <path d="M430 1300 Q440 1370 520 1380 H730 Q770 1370 750 1330" fill="none" stroke="#e8e8e0" strokeWidth="18" />
        <rect x="415" y="900" width="225" height="170" fill="#3a4a6a" stroke={INK} strokeWidth="8" />
      </g>
    </>);
  }

  if (m === 'dinding_retak') return svg(<>
    <Bata f={f} bh={110} moss={1.2} />
    <rect width="1080" height="1920" fill="#000" opacity="0.3" />
    <path d="M520 0 L560 300 L480 620 L600 900 L520 1250 L580 1600" stroke="#0a0808" strokeWidth="14" fill="none" />
    <path d="M560 300 L700 420 M600 900 L380 1040" stroke="#0a0808" strokeWidth="8" fill="none" />
    {[0, 1, 2].map((i) => <ellipse key={i} cx={260 + i * 300} cy={600 + i * 400} rx="140" ry="220" fill="#1a120e" opacity="0.6" />)}
    {[0, 1, 2, 3].map((i) => <path key={'t' + i} d={`M${300 + i * 160} 200 v${200 + md(f * 4 + i * 160, 1200)}`} stroke={AIR} strokeWidth="6" opacity="0.35" />)}
    {Array.from({length: 8}, (_, i) => <path key={'l' + i} d={`M${100 + i * 120} ${300 + (i % 3) * 200} q${Math.sin(f / 14 + i) * 18} 60 0 ${120}`} stroke={LM} strokeWidth="12" fill="none" />)}
  </>);

  if (m === 'sel' || m === 'sel_dekat') {
    const flick = Math.floor(f / 5) % 13 === 0 ? 0.4 : 1;
    if (m === 'sel_dekat') return svg(<>
      <rect width="1080" height="1920" fill="#0e100e" />
      <Bata f={f} bh={160} moss={0.4} />
      <rect width="1080" height="1920" fill="#000" opacity="0.7" />
      {[150, 930].map((x) => <g key={x}><rect x={x - 40} y="0" width="80" height="1920" fill="#5a3a28" stroke={INK} strokeWidth="8" />{Array.from({length: 10}, (_, i) => <ellipse key={i} cx={x + Math.sin(i) * 20} cy={i * 200 + 80} rx="26" ry="14" fill="#8a4a24" opacity="0.8" />)}</g>)}
      <ellipse cx="540" cy="900" rx="400" ry="600" fill="#f0e8c0" opacity={0.05 * flick} />
    </>);
    return svg(<>
      <Bata f={f} bh={100} moss={0.7} />
      <rect width="1080" height="1920" fill="#000" opacity={0.5 + (1 - flick) * 0.3} />
      <rect x="0" y="1440" width="1080" height="480" fill="#181a18" />
      <path d="M0 1440 H1080" stroke={BT} strokeWidth="14" />
      <ellipse cx="540" cy="900" rx="420" ry="640" fill="#d8e0d0" opacity={0.07 * flick} />
      <Debu f={f} n={20} o={0.4} />
    </>);
  }

  if (m === 'senter_dinding' || m === 'pilar' || m === 'gelap_senter') {
    const jx = m === 'senter_dinding' ? Math.sin(f * 0.9) * 160 + Math.sin(f * 2.3) * 60 : Math.sin(f / 9) * 30;
    const jy = m === 'senter_dinding' ? Math.cos(f * 1.3) * 120 : Math.cos(f / 11) * 20;
    return svg(<>
      {m === 'gelap_senter' ? <rect width="1080" height="1920" fill="#0a0c0a" /> : <Bata f={f} bh={m === 'pilar' ? 90 : 120} moss={0.6} />}
      {m === 'pilar' && <>
        <rect x="0" y="1460" width="1080" height="460" fill="#1a1c1a" />
        {[140, 940].map((x) => <g key={x}><rect x={x - 100} y="100" width="200" height="1380" fill={BT} stroke={INK} strokeWidth="10" /><rect x={x - 120} y="80" width="240" height="70" fill={BT_L} stroke={INK} strokeWidth="8" /><rect x={x + 30} y="150" width="60" height="1330" fill={BT_D} /><ellipse cx={x} cy="1300" rx="90" ry="60" fill={LM} opacity="0.8" /></g>)}
      </>}
      <defs><radialGradient id="pd-sn"><stop offset="0" stopColor="#fff6d8" stopOpacity="0.55" /><stop offset="0.6" stopColor="#fff6d8" stopOpacity="0.12" /><stop offset="1" stopColor="#000" stopOpacity="0" /></radialGradient>
        <mask id="pd-mk"><rect width="1080" height="1920" fill="#fff" /><ellipse cx={540 + jx} cy={900 + jy} rx="380" ry="460" fill="#000" /></mask></defs>
      <rect width="1080" height="1920" fill="#000" opacity="0.82" mask="url(#pd-mk)" />
      <ellipse cx={540 + jx} cy={900 + jy} rx="420" ry="500" fill="url(#pd-sn)" />
      <Debu f={f} n={22} o={0.5} />
    </>);
  }

  if (m === 'luar') return svg(<>
    <defs><linearGradient id="pd-sj" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#2a3a5a" /><stop offset="0.6" stopColor="#c87a5a" /><stop offset="1" stopColor="#e8b07a" /></linearGradient></defs>
    <rect width="1080" height="1920" fill="url(#pd-sj)" />
    <circle cx="760" cy="860" r="90" fill="#f8d8a0" opacity="0.8" />
    {[0, 1, 2].map((i) => { const x = md(f * 2 + i * 300, 1400) - 200; return <path key={i} d={`M${x} ${400 + i * 60} q14 -16 28 0 q14 -16 28 0`} stroke="#1a1a1a" strokeWidth="5" fill="none" />; })}
    <path d="M-60 1100 Q300 820 540 900 Q800 820 1140 1100 V1920 H-60 Z" fill="#3e5a32" stroke={INK} strokeWidth="8" />
    <path d="M260 1400 V1120 Q260 1020 380 1010 H700 Q820 1020 820 1120 V1400 Z" fill={BATA} stroke={INK} strokeWidth="8" />
    <path d="M440 1400 V1200 A100 100 0 0 1 640 1200 V1400 Z" fill="#0c0e0c" />
    {Array.from({length: 60}, (_, i) => <path key={'r' + i} d={`M${i * 18} 1920 q${Math.sin(f / 12 + i * 0.4) * 30} -200 ${Math.sin(f / 12 + i * 0.4) * 50} -${300 + (i % 5) * 70}`} stroke={i % 3 ? '#4a6a32' : '#6a8a3e'} strokeWidth="9" fill="none" />)}
  </>);

  if (m === 'ventilasi') return svg(<>
    <rect width="1080" height="1920" fill={BT} />
    {Array.from({length: 20}, (_, i) => <circle key={i} cx={(i * 211) % 1080} cy={(i * 307) % 1920} r={10 + (i % 4) * 6} fill={BT_D} opacity="0.5" />)}
    <rect x="300" y="700" width="480" height="300" fill="#0c0e0c" stroke={INK} strokeWidth="12" />
    <rect x="300" y="700" width="480" height="300" fill="#e8c890" opacity={0.15 + 0.05 * Math.sin(f / 6)} />
    {[0, 1, 2].map((i) => <rect key={i} x="300" y={760 + i * 90} width="480" height="18" fill={BT_D} />)}
    <path d="M300 1000 L120 1600 H960 L780 1000 Z" fill="#e8c890" opacity="0.08" />
    {Array.from({length: 10}, (_, i) => { const p = md(f / 40 + i / 10, 1); return <ellipse key={'d' + i} cx={340 + (i * 47) % 400 + p * (i % 2 ? 300 : -300)} cy={850 + p * 900} rx="14" ry="6" fill={i % 2 ? '#6a8a3e' : '#c8b07a'} opacity={1 - p} transform={`rotate(${f * 6 + i * 40} ${340 + (i * 47) % 400} ${850 + p * 900})`} />; })}
    {Array.from({length: 6}, (_, i) => { const p = md(f / 25 + i / 6, 1); return <path key={'w' + i} d={`M${400 + i * 50} ${870 + i * 20} l${p * 200 - 100} ${p * 500}`} stroke="#e8eee0" strokeWidth="3" opacity={0.3 * (1 - p)} />; })}
    {Array.from({length: 5}, (_, i) => <ellipse key={'m' + i} cx={200 + i * 180} cy={1300 + (i % 2) * 200} rx="90" ry="40" fill={LM} opacity="0.7" />)}
  </>);

  if (m === 'celah_mata') {
    const blink = md(f, 70) < 5;
    return svg(<>
      <Bata f={f} bh={120} moss={0.5} />
      <rect width="1080" height="1920" fill="#000" opacity="0.72" />
      <path d="M520 300 L600 560 L500 860 L620 1180 L540 1500" stroke="#000" strokeWidth="160" fill="none" />
      <g opacity={ease(T * 3)}>
        {!blink && <>
          <ellipse cx="545" cy="720" rx="60" ry="26" fill="#ff2a1a" opacity="0.35" /><ellipse cx="560" cy="860" rx="60" ry="26" fill="#ff2a1a" opacity="0.35" />
          <ellipse cx={545 + Math.sin(f / 15) * 6} cy="720" rx="20" ry="10" fill="#ff4a2a" /><ellipse cx={560 + Math.sin(f / 15) * 6} cy="860" rx="20" ry="10" fill="#ff4a2a" />
        </>}
      </g>
    </>);
  }

  if (m === 'pintu_keluar') return svg(<>
    <rect width="1080" height="1920" fill="#2a2e2c" />
    <Bata f={f} bh={90} moss={0.8} />
    <rect width="1080" height="1920" fill="#000" opacity="0.4" />
    <path d="M220 1700 V700 A320 320 0 0 1 860 700 V1700 Z" fill="#5a8ac0" />
    <path d="M220 1300 Q540 1220 860 1300 V1700 H220 Z" fill="#4a8a42" />
    {Array.from({length: 34}, (_, i) => <path key={i} d={`M${230 + i * 19} 1700 q${Math.sin(f / 10 + i * 0.5) * 18} -120 ${Math.sin(f / 10 + i * 0.5) * 30} -${160 + (i % 4) * 40}`} stroke={i % 2 ? '#5a9a4a' : '#3e7a34'} strokeWidth="8" fill="none" />)}
    <path d="M220 1700 L0 1920 H1080 L860 1700 Z" fill="#9ac8f0" opacity="0.18" />
    {Array.from({length: 8}, (_, i) => { const p = md(f / 30 + i / 8, 1); return <path key={'a' + i} d={`M${300 + i * 60} ${900 + i * 50} l${-200 * p} ${700 * p}`} stroke="#e8f0f8" strokeWidth="3" opacity={0.3 * (1 - p)} />; })}
    <rect x="0" y="1700" width="1080" height="220" fill={LANTAI} />
  </>);

  if (m === 'topi' || m === 'jejak') {
    const n = m === 'jejak' ? Math.min(6, Math.floor(T * 8)) : 0;
    return svg(<>
      <rect width="1080" height="1920" fill="#16181a" />
      <Bata f={f} bh={90} y0={0} h={760} moss={0.6} />
      <rect width="1080" height="760" fill="#000" opacity="0.5" />
      {m === 'jejak' && <><path d="M380 760 V420 A160 160 0 0 1 700 420 V760 Z" fill="#040404" />{Array.from({length: 6}, (_, i) => <rect key={i} x={380 + i * 56} y="300" width="14" height="460" fill="#5a3a28" />)}</>}
      <path d="M0 760 H1080 V1920 H0 Z" fill={LANTAI} />
      {Array.from({length: 7}, (_, i) => <path key={i} d={`M0 ${820 + i * 160} H1080`} stroke="#1e2220" strokeWidth="6" />)}
      <ellipse cx={m === 'topi' ? 640 : 760} cy="1400" rx="300" ry="70" fill="#3a4a52" opacity="0.8" />
      <ellipse cx={m === 'topi' ? 640 : 760} cy="1400" rx={200 + Math.sin(f / 12) * 20} ry="40" fill="none" stroke={AIR} strokeWidth="4" opacity="0.4" />
      {m === 'topi' && <g transform={`translate(380 1300) rotate(${Math.sin(f / 15) * 2})`}>
        <ellipse cx="0" cy="40" rx="230" ry="60" fill="#e8d098" stroke={INK} strokeWidth="8" />
        <path d="M-120 40 Q-120 -90 0 -100 Q120 -90 120 40 Z" fill="#e8d098" stroke={INK} strokeWidth="8" />
        <path d="M-118 10 H118" stroke="#c84a3a" strokeWidth="24" />
        <path d={`M110 10 q50 ${20 + Math.sin(f / 5) * 20} 90 ${40 + Math.sin(f / 4) * 25}`} stroke="#c84a3a" strokeWidth="16" fill="none" />
      </g>}
      {m === 'jejak' && Array.from({length: n}, (_, i) => { const x = 540 + (i % 2 ? 50 : -50), y = 1800 - i * 170; const s = 1 - i * 0.1; return <g key={i} transform={`translate(${x} ${y}) scale(${s})`} opacity={0.75}>
        <path d="M-30 40 Q-44 -20 -26 -60 Q0 -80 26 -60 Q40 -20 26 40 Q0 66 -30 40 Z" fill="#6a8a9a" stroke="#c8dce8" strokeWidth="4" />
        {[-30, -12, 4, 19, 32].map((dx, j) => <circle key={j} cx={dx} cy={-100 + Math.abs(dx) * 0.5} r={j === 0 ? 13 : 9} fill="#6a8a9a" stroke="#c8dce8" strokeWidth="3" />)}
      </g>; })}
      <Kabut y={1200} f={f} o={0.18} />
    </>);
  }

  return svg(<rect width="1080" height="1920" fill="#000" />);
};
export default Pendem;
