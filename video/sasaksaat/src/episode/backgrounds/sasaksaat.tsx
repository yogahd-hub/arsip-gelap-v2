import React from 'react';
import type {AssetProps} from '../../engine/types';

// Terowongan Sasaksaat + gerbong kereta malam. Warna: biru gelap batu basah, kuning lampu gerbong.
// Semua pose BERGERAK (kereta bergoyang, dinding melintas, lampu berkedip, tetesan jatuh, kabut, sorot senter).
const INK = '#04060a';
const B = '#22324a', BD = '#121c2c', BL = '#3e5676', BW = '#5a7898', K = '#ffc94a', KD = '#b07a20', KURSI = '#4a5e86', KURSI_D = '#33415e', LANTAI = '#1c2230';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };

const Blur = ({id, s}: {id: string; s: number}) => <defs><filter id={id} x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation={s} /></filter></defs>;
const Kabut: React.FC<{y: number; f: number; o?: number; c?: string}> = ({y, f, o = 0.25, c = '#6a86a8'}) => (
  <g opacity={o} filter="url(#ss-kb)"><Blur id="ss-kb" s={40} />
    <ellipse cx={540 + Math.sin(f / 40) * 90} cy={y} rx="720" ry="100" fill={c} />
    <ellipse cx={420 - Math.sin(f / 29) * 80} cy={y + 140} rx="620" ry="80" fill={c} opacity="0.8" />
  </g>
);
// dinding batu bergeser (blok batu, sambungan, kilau basah)
const DindingBatu: React.FC<{f: number; speed: number; y0?: number; h?: number; bh?: number; light?: number}> = ({f, speed, y0 = 0, h = 1920, bh = 150, light = 0}) => {
  const bw = bh * 1.8; const off = (f * speed) % (bw * 2);
  const rows = Math.ceil(h / bh) + 1;
  return <g>
    <rect x="0" y={y0} width="1080" height={h} fill={B} />
    {Array.from({length: rows}, (_, r) => Array.from({length: Math.ceil(1080 / bw) + 3}, (_, c) => {
      const x = c * bw - off + (r % 2 ? bw / 2 : 0) - bw; const y = y0 + r * bh;
      const shade = ((c * 7 + r * 3) % 4);
      return <rect key={r + '-' + c} x={x} y={y} width={bw - 8} height={bh - 8} rx="10" fill={[B, BL, BD, '#2c3e58'][shade]} stroke={INK} strokeWidth="5" />;
    }))}
    {Array.from({length: 6}, (_, i) => <path key={i} d={`M${((i * 223 - f * speed) % 1300 + 1300) % 1300 - 100} ${y0} v${h}`} stroke={BW} strokeWidth="10" opacity="0.12" />)}
    {light > 0 && <rect x="0" y={y0} width="1080" height={h} fill={K} opacity={light} />}
  </g>;
};
// perspektif terowongan: cincin batu bergerak mendekat (dir 1) atau menjauh (dir -1)
const Terowongan: React.FC<{f: number; speed?: number; vy?: number; glow?: number}> = ({f, speed = 0.006, vy = 860, glow = 0}) => {
  const N = 10;
  return <g>
    <rect width="1080" height="1920" fill={BD} />
    {Array.from({length: N}, (_, i) => {
      let k = ((i / N) + f * speed) % 1; if (k < 0) k += 1;
      const s = 0.06 + k * k * 1.6; const w = 900 * s, top = vy - 520 * s, bot = vy + 560 * s;
      return { k, el: <path key={i} d={`M${540 - w / 2} ${bot} V${top + w / 2} A${w / 2} ${w / 2} 0 0 1 ${540 + w / 2} ${top + w / 2} V${bot}`} fill="none" stroke={k > 0.5 ? BL : B} strokeWidth={4 + 24 * k} opacity={0.25 + 0.6 * k} /> };
    }).sort((a, b) => a.k - b.k).map((o) => o.el)}
    <ellipse cx="540" cy={vy} rx="60" ry="80" fill="#000" />
    {glow > 0 && <circle cx="540" cy={vy} r="110" fill={K} opacity={glow * 0.25} />}
    {/* lantai, rel konvergen */}
    <path d={`M0 1920 L500 ${vy + 60} H580 L1080 1920 Z`} fill={LANTAI} />
    {Array.from({length: 12}, (_, i) => { let k = ((i / 12) + f * speed * 1.4) % 1; if (k < 0) k += 1; const y = vy + 60 + (1920 - vy - 60) * k * k; const hw = 40 + 520 * k * k; return <rect key={i} x={540 - hw} y={y} width={hw * 2} height={4 + 30 * k * k} fill="#3a2a1e" opacity={0.4 + 0.5 * k} />; })}
    <path d={`M200 1920 L528 ${vy + 60} M880 1920 L552 ${vy + 60}`} stroke="#8aa0b8" strokeWidth="12" opacity="0.7" />
  </g>;
};
// lorong interior gerbong (perspektif) dengan lampu
const Lorong: React.FC<{f: number; lamp: number; rock?: number}> = ({f, lamp, rock = 1}) => {
  const vx = 540, vy = 820; const dy = Math.sin(f / 4) * 4 * rock;
  return <g transform={`translate(0 ${dy})`}>
    <rect width="1080" height="1920" fill="#141a26" />
    <path d={`M0 0 H1080 L${vx + 90} ${vy - 120} H${vx - 90} Z`} fill="#1e2636" />
    <path d={`M0 1920 H1080 L${vx + 90} ${vy + 90} H${vx - 90} Z`} fill={LANTAI} />
    <rect x={vx - 90} y={vy - 120} width="180" height="210" fill="#0a0e16" stroke={INK} strokeWidth="4" />
    {/* jendela gelap di dinding kiri-kanan dengan dinding batu melintas */}
    {[0.3, 0.5, 0.72, 1].map((k, i) => <g key={i}>
      {[-1, 1].map((sd) => { const x = vx + sd * (100 + 440 * k) - (sd < 0 ? 70 * k : 0); return <g key={sd}>
        <rect x={x} y={vy - 100 - 260 * k} width={70 * k} height={170 * k} fill="#05080e" stroke="#2a3448" strokeWidth={4 * k + 1} />
        <rect x={x} y={vy - 100 - 260 * k + ((f * 9 + i * 40) % (170 * k))} width={70 * k} height={6 * k} fill={K} opacity="0.25" />
      </g>; })}
    </g>)}
    {/* kursi kiri-kanan */}
    {[0.22, 0.32, 0.44, 0.58, 0.76, 1.0].map((k, i) => [-1, 1].map((sd) => {
      const w = 230 * k, h = 300 * k, x = sd < 0 ? vx - 110 - 470 * k : vx + 110 + 470 * k - w, y = vy + 70 + 330 * k - h;
      return <g key={i + '' + sd}>
        <rect x={x} y={y} width={w} height={h} rx={20 * k} fill={KURSI} stroke={INK} strokeWidth={4 + 4 * k} />
        <rect x={x} y={y} width={w} height={h * 0.28} rx={20 * k} fill={KURSI_D} />
      </g>;
    }))}
    {/* lampu langit-langit */}
    {[0.25, 0.42, 0.62, 0.9].map((k, i) => <g key={i}>
      <rect x={vx - 110 * k} y={vy - 130 - 600 * k} width={220 * k} height={26 * k + 4} rx="6" fill={lamp > 0.3 ? '#fff0b8' : '#3a3a30'} />
      <ellipse cx={vx} cy={vy - 100 - 560 * k} rx={300 * k} ry={140 * k} fill={K} opacity={0.12 * lamp} />
    </g>)}
    <rect width="1080" height="1920" fill={K} opacity={0.08 * lamp} />
    <rect width="1080" height="1920" fill="#000" opacity={0.4 * (1 - lamp)} />
  </g>;
};
// bingkai jendela kereta (dari dalam) dengan isi terpotong
const Jendela: React.FC<{children?: React.ReactNode; x?: number; y?: number; w?: number; h?: number; id: string}> = ({children, x = 120, y = 300, w = 840, h = 1100, id}) => (
  <g>
    <defs><clipPath id={id}><rect x={x} y={y} width={w} height={h} rx="70" /></clipPath></defs>
    <rect x={x - 50} y={y - 50} width={w + 100} height={h + 100} rx="100" fill="#2a3448" stroke={INK} strokeWidth="10" />
    <rect x={x} y={y} width={w} height={h} rx="70" fill="#020306" />
    <g clipPath={`url(#${id})`}>{children}</g>
    <rect x={x} y={y} width={w} height={h} rx="70" fill="none" stroke="#5a6a88" strokeWidth="8" />
  </g>
);
const Embun: React.FC<{f: number; o: number; seed?: number}> = ({f, o, seed = 0}) => <g>
  <rect width="1080" height="1920" fill="#b8c8dc" opacity={o * 0.55} />
  {Array.from({length: 46}, (_, i) => <circle key={i} cx={(i * 173 + seed) % 1080} cy={(i * 311 + seed) % 1920} r={4 + (i % 4) * 3} fill="#e0ecf8" opacity={o * 0.8} />)}
  {Array.from({length: 7}, (_, i) => { const x = 160 + i * 120, y = ((f * (2 + i % 3) + i * 230) % 1300) + 250; return <g key={'d' + i} opacity={o}><path d={`M${x} ${y - 160} Q${x + 4} ${y - 60} ${x} ${y}`} stroke="#e0ecf8" strokeWidth="5" fill="none" opacity="0.6" /><circle cx={x} cy={y} r="9" fill="#e8f2ff" /></g>; })}
</g>;
const Pintu: React.FC<{f: number; shake: number}> = ({f, shake}) => (
  <g transform={`translate(${Math.sin(f * 2.1) * shake} ${Math.cos(f * 1.7) * shake * 0.5})`}>
    <path d="M0 0 H1080 V1920 H0 Z M300 520 Q300 470 350 470 H730 Q780 470 780 520 V1060 Q780 1110 730 1110 H350 Q300 1110 300 1060 Z" fillRule="evenodd" fill="#3c4a5e" stroke={INK} strokeWidth="10" />
    <rect x="150" y="160" width="780" height="1760" fill="none" stroke="#2a3446" strokeWidth="16" />
    {Array.from({length: 10}, (_, i) => <circle key={i} cx={180 + (i % 2) * 720} cy={240 + Math.floor(i / 2) * 340} r="12" fill="#6a7a90" />)}
    <rect x="760" y="1230" width="60" height="220" rx="22" fill="#7a8aa0" stroke={INK} strokeWidth="8" />
    <rect x="210" y="1500" width="660" height="40" fill="#2a3446" />
    <path d="M330 500 L460 500 L340 760 Z" fill="#fff" opacity="0.06" />
  </g>
);

const Sasaksaat: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const m = pose ?? 'jendela_gelap';
  const T = f / Math.max(1, D);
  const rock = Math.sin(f / 4) * 4;
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920">{c}</svg>;

  if (m === 'jendela_gelap' || m === 'pantulan') return svg(<g transform={`translate(0 ${rock})`}>
    <rect width="1080" height="1920" fill="#10161f" />
    <rect width="1080" height="1920" fill={K} opacity="0.06" />
    <Jendela id="ss-j1" x={m === 'pantulan' ? 90 : 300} y={m === 'pantulan' ? 260 : 260} w={m === 'pantulan' ? 900 : 700} h={1120}>
      {/* lampu terowongan melintas di luar */}
      {[0, 1].map((i) => <rect key={i} x={((1500 - f * 55 - i * 900) % 1800 + 1800) % 1800 - 300} y="700" width="240" height="14" rx="7" fill={K} opacity="0.35" />)}
      {/* pantulan interior: lampu dan kursi kosong (kabur, goyang) */}
      <g opacity={m === 'pantulan' ? 0.6 : 0.38} filter="url(#ss-rf)" transform={`translate(${Math.sin(f / 9) * 8} 0)`}>
        <Blur id="ss-rf" s={m === 'pantulan' ? 6 : 4} />
        {[0, 1, 2, 3].map((i) => <rect key={i} x={340 + i * 150 - (m === 'pantulan' ? 200 : 0)} y={340 + i * 22} width={120 - i * 14} height="20" rx="8" fill="#fff0b8" />)}
        {[0, 1, 2, 3].map((i) => <g key={'s' + i}>
          <rect x={360 + i * 140 - (m === 'pantulan' ? 220 : 0)} y={900 - i * 50} width={130 - i * 15} height={260 - i * 30} rx="16" fill="#5a6a8a" />
          <rect x={700 - i * 30 - (m === 'pantulan' ? 120 : 0)} y={950 - i * 50} width={120 - i * 15} height={240 - i * 30} rx="16" fill="#5a6a8a" />
        </g>)}
      </g>
      <path d="M380 300 Q560 260 760 290" stroke="#fff" strokeWidth="18" opacity="0.06" fill="none" />
    </Jendela>
    {m === 'jendela_gelap' && <>
      <rect x="0" y="0" width="230" height="1920" fill="#1c2434" />
      <rect x="20" y="300" width="190" height="900" rx="40" fill={KURSI} stroke={INK} strokeWidth="8" />
      <rect x="0" y="1460" width="1080" height="460" fill="#161c28" />
      <rect x="300" y="1430" width="700" height="40" fill="#2a3448" />
    </>}
  </g>);

  if (m === 'ponsel') {
    const blink = Math.floor(f / 18) % 2 === 0;
    return svg(<g transform={`translate(0 ${rock * 0.7})`}>
      <rect width="1080" height="1920" fill="#0c1018" />
      <path d="M0 900 Q540 760 1080 900 V1920 H0 Z" fill="#1c2232" />
      <path d="M100 1000 Q540 900 980 1000" stroke="#121624" strokeWidth="14" fill="none" />
      <ellipse cx="540" cy="1050" rx="520" ry="300" fill="#8ab0ff" opacity="0.08" />
      <g transform="rotate(-6 540 1000)">
        <rect x="330" y="560" width="420" height="820" rx="50" fill="#0a0a0e" stroke="#3a3e48" strokeWidth="10" />
        <rect x="350" y="590" width="380" height="760" rx="34" fill="#16202e" opacity={0.85 + 0.15 * Math.sin(f / 3)} />
        <text x="380" y="640" fontSize="28" fill="#8a9ab0" fontFamily="sans-serif">00.47</text>
        <g transform="translate(560 900)" opacity={blink ? 1 : 0.35}>
          {[0, 1, 2, 3].map((i) => <rect key={i} x={-90 + i * 50} y={40 - i * 30} width="34" height={20 + i * 30} rx="6" fill="#5a6a80" />)}
          <path d="M-110 70 L110 -110" stroke="#ff4a3a" strokeWidth="16" strokeLinecap="round" />
        </g>
        <text x="540" y="1100" fontSize="46" fontWeight="bold" fill="#c8d4e6" textAnchor="middle" fontFamily="sans-serif">No Signal</text>
        <text x="540" y="1150" fontSize="28" fill="#7a8aa0" textAnchor="middle" fontFamily="sans-serif">Tidak ada layanan</text>
      </g>
      <path d="M260 1500 Q300 1300 360 1260 L420 1300 Q400 1450 400 1600 Z" fill="#b07a52" stroke={INK} strokeWidth="6" />
    </g>);
  }

  if (m === 'embun_luar' || m === 'embun_dalam' || m === 'jari' || m === 'telapak') {
    const dalam = m !== 'embun_luar';
    const frost = m === 'embun_luar' ? 0.25 : m === 'embun_dalam' ? 0.15 + ease(T) * 0.6 : 0.65;
    const jariIn = ease((T - 0.1) / 0.5);
    const tel = ease((T - 0.15) / 0.5);
    return svg(<g transform={`translate(0 ${rock * 0.5})`}>
      <rect width="1080" height="1920" fill="#03050a" />
      {[0, 1, 2].map((i) => <rect key={i} x={((1400 - f * 60 - i * 700) % 2100 + 2100) % 2100 - 400} y={500 + i * 420} width="300" height="12" rx="6" fill={K} opacity="0.3" />)}
      <g opacity="0.5"><DindingBatu f={f} speed={50} bh={220} /></g>
      <rect width="1080" height="1920" fill="#02040a" opacity="0.55" />
      {m === 'jari' && <g opacity={0.25 + jariIn * 0.6} transform={`translate(0 ${(1 - jariIn) * -500})`}>
        {[0, 1, 2, 3].map((i) => <g key={i}>
          <path d={`M${330 + i * 110} 200 Q${320 + i * 112} 600 ${350 + i * 104} ${880 - Math.abs(i - 1.5) * 60}`} stroke="#d8e2ea" strokeWidth="46" strokeLinecap="round" fill="none" />
          <path d={`M${350 + i * 104} ${880 - Math.abs(i - 1.5) * 60} l6 90`} stroke="#0a0a0e" strokeWidth="26" strokeLinecap="round" />
        </g>)}
        <path d="M300 0 Q560 -40 800 0 L780 260 Q560 300 320 260 Z" fill="#c8d4de" />
      </g>}
      <Embun f={f} o={frost} seed={dalam ? 91 : 0} />
      {m === 'jari' && <g opacity={jariIn * 0.9}>{[0, 1, 2, 3].map((i) => <ellipse key={i} cx={350 + i * 104} cy={860 - Math.abs(i - 1.5) * 60} rx="30" ry="46" fill="#0a1424" opacity="0.5" />)}</g>}
      {m === 'telapak' && <g opacity={tel}>
        <path d="M430 1280 Q400 1060 460 980 L700 990 Q760 1060 720 1290 Q580 1350 430 1280 Z" fill="#0c1626" opacity="0.75" />
        {[0, 1, 2, 3].map((i) => <g key={i}>
          <path d={`M${470 + i * 70} 1000 L${450 + i * 76} ${700 - Math.abs(i - 1.5) * 60}`} stroke="#0c1626" strokeWidth="44" strokeLinecap="round" opacity="0.75" />
          <path d={`M${450 + i * 76} ${700 - Math.abs(i - 1.5) * 60} L${446 + i * 78} ${560 - Math.abs(i - 1.5) * 60}`} stroke="#000" strokeWidth="16" strokeLinecap="round" />
        </g>)}
        <path d="M430 1180 Q360 1120 330 1020" stroke="#0c1626" strokeWidth="44" strokeLinecap="round" opacity="0.75" />
        {[0, 1, 2].map((i) => <path key={'t' + i} d={`M${480 + i * 90} 1290 v${60 + ((f * 3 + i * 50) % 260)}`} stroke="#0c1626" strokeWidth="10" opacity="0.6" />)}
      </g>}
      <rect x="0" y="0" width="1080" height="120" fill="#1c2434" /><rect x="0" y="1800" width="1080" height="120" fill="#1c2434" />
    </g>);
  }

  if (m === 'mulut' || m === 'ukiran') {
    if (m === 'ukiran') {
      const drip = (f % 60) / 60;
      return svg(<>
        <rect width="1080" height="1920" fill="#060a14" />
        <path d="M-100 1920 V900 A640 640 0 0 1 1180 900 V1920 H900 V1000 A360 360 0 0 0 180 1000 V1920 Z" fill={B} stroke={INK} strokeWidth="10" />
        {Array.from({length: 11}, (_, i) => { const a = Math.PI + (i / 10) * Math.PI; return <path key={i} d={`M${540 + Math.cos(a) * 380} ${1000 + Math.sin(a) * 380} L${540 + Math.cos(a) * 640} ${900 + Math.sin(a) * 640}`} stroke={INK} strokeWidth="8" />; })}
        <rect x="400" y="220" width="280" height="180" rx="10" fill={BL} stroke={INK} strokeWidth="10" />
        <text x="540" y="350" fontSize="110" fontWeight="bold" fill="#14202e" textAnchor="middle" fontFamily="serif">1902</text>
        {Array.from({length: 18}, (_, i) => <ellipse key={i} cx={200 + (i * 137) % 700} cy={430 + (i * 91) % 380} rx={40 + (i % 3) * 20} ry="22" fill="#2a5a3a" opacity="0.85" />)}
        {[0, 1, 2].map((i) => <path key={'l' + i} d={`M${420 + i * 110} 400 q${Math.sin(f / 15 + i) * 12} 80 0 ${140 + i * 30}`} stroke="#2a5a3a" strokeWidth="10" fill="none" />)}
        <circle cx="560" cy={420 + drip * 900} r="12" fill="#a8c8f0" opacity={drip < 0.95 ? 0.9 : 0} />
        <Kabut y={1500} f={f} o={0.3} />
      </>);
    }
    const head = ease(T);
    return svg(<>
      <rect width="1080" height="1920" fill="#060a16" />
      <circle cx="830" cy="260" r="60" fill="#c8d4e8" opacity="0.7" />
      <path d="M0 400 Q300 300 540 380 Q800 320 1080 420 V1920 H0 Z" fill="#0c1424" />
      {Array.from({length: 14}, (_, i) => <path key={i} d={`M${(i * 90) % 1080} ${430 + (i % 4) * 40} l40 -100 l40 100`} fill="#101c2c" />)}
      <path d="M180 1500 V900 A360 360 0 0 1 900 900 V1500 Z" fill={B} stroke={INK} strokeWidth="12" />
      <path d="M300 1500 V960 A240 240 0 0 1 780 960 V1500 Z" fill="#000" />
      {Array.from({length: 9}, (_, i) => { const a = Math.PI + (i / 8) * Math.PI; return <path key={i} d={`M${540 + Math.cos(a) * 240} ${960 + Math.sin(a) * 240} L${540 + Math.cos(a) * 360} ${900 + Math.sin(a) * 360}`} stroke={INK} strokeWidth="7" />; })}
      <path d="M0 1500 H1080 V1920 H0 Z" fill="#141a26" />
      <path d="M160 1920 L470 1500 M920 1920 L610 1500" stroke="#8aa0b8" strokeWidth="14" />
      {Array.from({length: 8}, (_, i) => { const k = ((i / 8) + f * 0.004) % 1; const y = 1500 + 420 * k * k; const hw = 80 + 420 * k; return <rect key={i} x={540 - hw} y={y} width={hw * 2} height={6 + 18 * k} fill="#3a2a1e" />; })}
      {/* sorot lampu kereta dari belakang kamera makin terang, menerangi mulut terowongan */}
      <path d="M540 1920 L300 1500 H780 Z" fill={K} opacity={0.08 + head * 0.22} />
      <ellipse cx="540" cy="1300" rx="380" ry="320" fill={K} opacity={head * 0.12} />
      <Kabut y={1400} f={f} o={0.35} />
    </>);
  }

  if (m === 'lorong_gerbong') return svg(<Lorong f={f} lamp={0.75 + 0.1 * Math.sin(f / 5) - (Math.floor(f / 7) % 13 === 0 ? 0.4 : 0)} />);
  if (m === 'gerbong_kedip') {
    const t = T; const lamp = t < 0.22 ? 0.9 : t < 0.27 ? 0 : t < 0.33 ? 0.9 : t < 0.38 ? 0 : t < 0.45 ? 0.7 : 0.45 + 0.05 * Math.sin(f / 2);
    return svg(<Lorong f={f} lamp={lamp} />);
  }

  if (m === 'dinding_lewat') return svg(<g transform={`translate(0 ${rock})`}>
    <rect width="1080" height="1920" fill="#10161f" />
    <Jendela id="ss-j2" x={90} y={240} w={900} h={1200}>
      <DindingBatu f={f} speed={70} bh={200} light={0} />
      {[0, 1].map((i) => <ellipse key={i} cx={((1600 - f * 70 - i * 1200) % 2400 + 2400) % 2400 - 400} cy="840" rx="260" ry="700" fill={K} opacity="0.22" />)}
      <rect x="90" y="240" width="900" height="1200" fill="#000" opacity="0.25" />
      {Array.from({length: 10}, (_, i) => <path key={i} d={`M${((i * 140 - f * 70) % 1100 + 1100) % 1100} ${300 + i * 110} h-260`} stroke="#c8dcf0" strokeWidth="4" opacity="0.18" />)}
    </Jendela>
    <rect x="0" y="1480" width="1080" height="440" fill="#161c28" />
  </g>);

  if (m === 'terowongan_kosong' || m === 'dalam_terowongan' || m === 'senter' || m === 'titik_lampu' || m === 'keluar') {
    const bob = m === 'senter' ? Math.abs(Math.sin(f / 7)) * 14 : 0;
    const spd = m === 'terowongan_kosong' ? 0.003 : m === 'senter' ? 0.004 : m === 'titik_lampu' ? -0.004 : m === 'keluar' ? 0.008 : 0;
    return svg(<g transform={`translate(0 ${bob})`}>
      <Terowongan f={f} speed={spd} vy={m === 'titik_lampu' ? 760 : 860} />
      {m === 'titik_lampu' && <g>
        <circle cx="540" cy="760" r={30 - ease(T) * 22} fill="#fff0b8" />
        <circle cx="540" cy="760" r={140 - ease(T) * 90} fill={K} opacity="0.3" />
      </g>}
      {m === 'keluar' && <g>
        <ellipse cx="540" cy="860" rx={60 + ease(T) * 220} ry={80 + ease(T) * 290} fill="#2a4a7a" />
        {Array.from({length: 20}, (_, i) => <circle key={i} cx={540 + Math.cos(i) * (30 + ease(T) * 180)} cy={830 + Math.sin(i * 1.7) * (40 + ease(T) * 200)} r="3" fill="#e0ecff" opacity="0.8" />)}
        {Array.from({length: 9}, (_, i) => { const p = ((f * 0.03 + i / 9) % 1); return <path key={'w' + i} d={`M${540 + Math.cos(i * 2.3) * 900 * p} ${860 + Math.sin(i * 2.3) * 1100 * p} l${Math.cos(i * 2.3) * 140 * p} ${Math.sin(i * 2.3) * 170 * p}`} stroke="#c8dcf0" strokeWidth="4" opacity={0.4 * p} />; })}
      </g>}
      {m === 'senter' && <g>
        <defs><radialGradient id="ss-sn"><stop offset="0" stopColor="#fff6d0" stopOpacity="0.55" /><stop offset="1" stopColor="#fff6d0" stopOpacity="0" /></radialGradient></defs>
        <ellipse cx={540 + Math.sin(f / 18) * 180} cy={1300 + Math.cos(f / 23) * 60} rx="380" ry="260" fill="url(#ss-sn)" />
        <path d={`M540 1920 L${360 + Math.sin(f / 18) * 180} 1200 H${720 + Math.sin(f / 18) * 180} Z`} fill="#fff6d0" opacity="0.06" />
        {Array.from({length: 6}, (_, i) => <ellipse key={i} cx={300 + i * 100 + Math.sin(f / 18) * 120} cy={1500 + (i % 2) * 80} rx="60" ry="10" fill="#a8c8f0" opacity="0.25" />)}
      </g>}
      {m === 'dalam_terowongan' && Array.from({length: 5}, (_, i) => <ellipse key={i} cx={300 + i * 120} cy={1650 + (i % 2) * 60} rx={70 + Math.sin(f / 10 + i) * 10} ry="12" fill="#6a8ab0" opacity="0.25" />)}
      <Kabut y={1100} f={f} o={m === 'keluar' ? 0.4 : 0.28} />
    </g>);
  }

  if (m === 'rel_atas') {
    const off = (f * 6) % 180;
    return svg(<>
      <rect width="1080" height="1920" fill="#10141c" />
      {Array.from({length: 120}, (_, i) => <circle key={i} cx={(i * 97) % 1080} cy={((i * 131 + f * 6) % 1920)} r={6 + (i % 3) * 3} fill="#2a3040" />)}
      {Array.from({length: 13}, (_, i) => { const y = i * 180 + off - 180; const p = y / 1920; return <rect key={i} x={240 - p * 40} y={y} width={600 + p * 80} height="70" fill="#4a3624" stroke={INK} strokeWidth="5" />; })}
      <path d="M380 0 L360 1920 M700 0 L720 1920" stroke="#7a8aa0" strokeWidth="30" />
      <path d="M380 0 L360 1920 M700 0 L720 1920" stroke="#b8c8dc" strokeWidth="8" />
      <defs><linearGradient id="ss-ra" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#000" stopOpacity="1" /><stop offset="0.55" stopColor="#000" stopOpacity="0" /></linearGradient></defs>
      <rect width="1080" height="1920" fill="url(#ss-ra)" />
    </>);
  }

  if (m === 'tetes') {
    const P = 45; const p = (f % P) / P;
    return svg(<>
      <rect width="1080" height="1920" fill="#080c14" />
      <path d="M0 0 H1080 V420 Q800 520 540 460 Q300 520 0 420 Z" fill={B} stroke={INK} strokeWidth="8" />
      {Array.from({length: 8}, (_, i) => <path key={i} d={`M${i * 140} 0 l60 ${300 + (i % 3) * 60}`} stroke={INK} strokeWidth="6" />)}
      <ellipse cx="540" cy={470 + (p < 0.4 ? p * 40 : 16)} rx="16" ry={p < 0.4 ? 14 + p * 20 : 20} fill="#a8c8f0" opacity={p < 0.4 ? 0.9 : 0.4} />
      {p >= 0.4 && p < 0.85 && <ellipse cx="540" cy={480 + ((p - 0.4) / 0.45) * 900} rx="14" ry="22" fill="#a8c8f0" />}
      <rect x="140" y="1400" width="800" height="200" fill="#4a3624" stroke={INK} strokeWidth="8" />
      {Array.from({length: 6}, (_, i) => <path key={i} d={`M160 ${1430 + i * 28} h760`} stroke="#3a2818" strokeWidth="5" />)}
      <ellipse cx="540" cy="1400" rx="160" ry="26" fill="#2a3a52" opacity="0.6" />
      {p >= 0.85 && <g opacity={1 - (p - 0.85) / 0.15}>
        <ellipse cx="540" cy="1400" rx={20 + (p - 0.85) * 900} ry={6 + (p - 0.85) * 120} fill="none" stroke="#a8c8f0" strokeWidth="5" />
        {[-1, 1].map((d) => <circle key={d} cx={540 + d * (p - 0.85) * 600} cy={1380 - (p - 0.85) * 400} r="7" fill="#a8c8f0" />)}
      </g>}
      <ellipse cx="540" cy="1000" rx="300" ry="600" fill="#6a8ab0" opacity="0.05" />
    </>);
  }

  if (m === 'ceruk' || m === 'ceruk_dekat') {
    const sx = 540 + Math.sin(f / 25) * 140;
    if (m === 'ceruk_dekat') return svg(<>
      <DindingBatu f={0} speed={0} bh={320} />
      <rect width="1080" height="1920" fill="#000" opacity="0.45" />
      {Array.from({length: 9}, (_, i) => <path key={i} d={`M${100 + i * 110} 0 v${((f * 4 + i * 200) % 1920)}`} stroke="#a8c8f0" strokeWidth="5" opacity="0.25" />)}
      <ellipse cx={sx} cy="900" rx="520" ry="700" fill="#fff6d0" opacity="0.08" />
    </>);
    return svg(<>
      <DindingBatu f={0} speed={0} bh={170} />
      <rect width="1080" height="1920" fill="#000" opacity="0.35" />
      {/* ceruk penyelamatan: lengkung masuk di dinding */}
      <path d="M260 1460 V640 A280 280 0 0 1 820 640 V1460 Z" fill="#05070c" stroke={BW} strokeWidth="14" />
      <path d="M300 1460 V660 A240 240 0 0 1 780 660 V1460" fill="none" stroke="#000" strokeWidth="30" opacity="0.6" />
      <rect x="0" y="1460" width="1080" height="460" fill={LANTAI} />
      <path d="M0 1600 H1080 M0 1780 H1080" stroke="#8aa0b8" strokeWidth="14" />
      {Array.from({length: 7}, (_, i) => <rect key={i} x={i * 170} y="1580" width="90" height="240" fill="#3a2a1e" opacity="0.6" />)}
      {/* sorot senter menyapu dinding pelan */}
      <ellipse cx={sx} cy="1000" rx="360" ry="520" fill="#fff6d0" opacity="0.1" />
      {Array.from({length: 6}, (_, i) => <circle key={'d' + i} cx={160 + i * 160} cy={((f * 5 + i * 300) % 1400) + 100} r="6" fill="#a8c8f0" opacity="0.5" />)}
      <Kabut y={1450} f={f} o={0.3} />
    </>);
  }

  if (m === 'pintu_sambung' || m === 'pintu_kaca') return svg(<g>
    <rect width="1080" height="1920" fill="#06080e" />
    {/* ruang sambungan di balik kaca: gelap, satu lampu redup berkedip */}
    <rect x="300" y="470" width="480" height="640" fill="#0e1420" />
    <path d="M300 1110 L420 880 H660 L780 1110 Z" fill="#141a26" />
    <rect x="420" y="560" width="240" height="320" fill="#0a0e16" stroke="#1e2636" strokeWidth="8" />
    <circle cx="540" cy="520" r="18" fill="#fff0b8" opacity={Math.floor(f / 5) % 9 === 0 ? 0.1 : 0.6} />
    <ellipse cx="540" cy="560" rx="200" ry="120" fill={K} opacity={Math.floor(f / 5) % 9 === 0 ? 0.02 : 0.12} />
    {m === 'pintu_sambung' && <Pintu f={f} shake={3} />}
    <rect width="1080" height="1920" fill={K} opacity="0.04" />
  </g>);

  if (m === 'kabel') {
    const ang = Math.sin(f / 22) * 18; const lx = 540 + Math.sin((ang * Math.PI) / 180) * 420;
    return svg(<>
      <DindingBatu f={0} speed={0} bh={180} />
      <rect width="1080" height="1920" fill="#000" opacity="0.55" />
      {[0, 1, 2].map((i) => <path key={i} d={`M-40 ${520 + i * 60} Q540 ${640 + i * 60 + Math.sin(f / 30 + i) * 20} 1120 ${520 + i * 60}`} stroke={['#141414', '#2a1a10', '#1a1a2a'][i]} strokeWidth={22 - i * 4} fill="none" />)}
      {[200, 540, 880].map((x) => <rect key={x} x={x - 20} y="560" width="40" height="40" fill="#3a3e48" />)}
      <g transform={`rotate(${ang} 540 300)`}>
        <line x1="540" y1="300" x2="540" y2="720" stroke="#1a1a1a" strokeWidth="8" />
        <path d="M500 720 H580 L620 800 H460 Z" fill="#3a3e48" stroke={INK} strokeWidth="6" />
        <ellipse cx="540" cy="810" rx="50" ry="16" fill="#fff0b8" />
        <path d="M480 810 L240 1700 H840 L600 810 Z" fill={K} opacity="0.13" />
      </g>
      <ellipse cx={lx} cy="1650" rx="280" ry="90" fill={K} opacity="0.16" />
    </>);
  }

  if (m === 'karcis') return svg(<g transform={`translate(0 ${rock})`}>
    <rect width="1080" height="1920" fill="#121824" />
    <Jendela id="ss-j3" x={540} y={240} w={500} h={760}>
      <rect x="540" y="240" width="500" height="760" fill="#0a1426" />
      {Array.from({length: 12}, (_, i) => <path key={i} d={`M${((i * 97 - f * 10) % 600 + 600) % 600 + 520} ${620 + (i % 4) * 40} l30 -80 l30 80`} fill="#0e1a30" />)}
      <circle cx="900" cy="380" r="40" fill="#c8d4e8" opacity="0.6" />
    </Jendela>
    <rect x="80" y="300" width="400" height="1000" rx="50" fill={KURSI} stroke={INK} strokeWidth="10" />
    <rect x="80" y="300" width="400" height="260" rx="50" fill={KURSI_D} />
    <rect x="60" y="1180" width="1000" height="80" fill="#3a4458" stroke={INK} strokeWidth="8" />
    <path d="M460 1120 H1040 L1000 1200 H500 Z" fill="#5a6476" stroke={INK} strokeWidth="8" />
    <g transform={`rotate(${-8 + Math.sin(f / 6) * 3} 740 1150)`}>
      <rect x="640" y="1090" width="220" height="90" rx="6" fill="#d8c8a0" stroke={INK} strokeWidth="5" />
      <rect x="650" y="1100" width="60" height="70" fill="#b8a070" />
      {[0, 1, 2].map((i) => <rect key={i} x="725" y={1105 + i * 22} width={110 - i * 20} height="10" fill="#8a7450" />)}
    </g>
    <rect x="0" y="1260" width="1080" height="660" fill={LANTAI} />
    <rect width="1080" height="1920" fill={K} opacity="0.07" />
  </g>);

  return svg(<rect width="1080" height="1920" fill="#000" />);
};
export default Sasaksaat;
