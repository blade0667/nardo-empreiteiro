import React from "react";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame } from "remotion";
import { loadFont as loadDisplay } from "@remotion/google-fonts/BarlowCondensed";
import { loadFont as loadBody } from "@remotion/google-fonts/Barlow";
import { loadFont as loadMono } from "@remotion/google-fonts/IBMPlexMono";
import { C, CHIM, EMP, ND, NL, QR, ROOF, WM, WM_GROUPS } from "./brand";

const { fontFamily: DISPLAY } = loadDisplay("normal", { weights: ["600", "700", "800"], subsets: ["latin", "latin-ext"] });
const { fontFamily: BODY } = loadBody("normal", { weights: ["500", "600"], subsets: ["latin", "latin-ext"] });
const { fontFamily: MONO } = loadMono("normal", { weights: ["500"], subsets: ["latin"] });

// Assinatura de movimento da marca (mesma do site e do media kit)
const OBRA = Easing.bezier(0.05, 0.7, 0.1, 1);
const PESO = Easing.bezier(0.3, 0, 0.2, 1);
const ACEL = Easing.bezier(0.3, 0, 1, 1);

const t = (f: number, a: number, b: number, ease = OBRA) =>
  interpolate(f, [a, b], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: ease });

/* ---------- peças da marca ---------- */

const Simbolo: React.FC<{ f: number; start?: number; roof?: string; n?: string; still?: boolean }> = ({
  f, start = 0, roof = C.laranja, n = "#fff", still,
}) => {
  const s = still ? 999 : f - start;
  const nl = t(s, 0, 14);
  const nd = t(s, 4, 18);
  const ch = t(s, 7, 22);
  const rf = t(s, 12, 32, PESO);
  const roofY = interpolate(rf, [0, 0.8, 1], [-80, 3, 0]);
  return (
    <svg viewBox="0 0 256 256" width="100%" height="100%" style={{ overflow: "visible" }}>
      <path d={NL} fill={n} style={{ transformBox: "fill-box", transformOrigin: "50% 100%", transform: `scaleY(${nl})` }} />
      <path d={ND} fill={n} opacity={nd} style={{ transform: `translate(${(1 - nd) * -28}px, ${(1 - nd) * -30}px)` }} />
      <path d={CHIM} fill={roof} style={{ transformBox: "fill-box", transformOrigin: "50% 100%", transform: `scaleY(${ch})` }} />
      <path d={ROOF} fill={roof} opacity={Math.min(1, rf * 1.8)} style={{ transform: `translateY(${roofY}px)` }} />
    </svg>
  );
};

const Wordmark: React.FC<{ f: number; start?: number; color?: string; sub?: string; still?: boolean }> = ({
  f, start = 0, color = "#fff", sub = C.lilas, still,
}) => {
  const s = still ? 999 : f - start;
  return (
    <svg viewBox="0 0 414 140" width="100%" style={{ overflow: "visible", display: "block" }}>
      {WM_GROUPS.map((g, i) => {
        const p = t(s, i * 2, i * 2 + 14);
        return (
          <g key={i} opacity={p} transform={`translate(0 ${(1 - p) * 40})`}>
            {g.map((k) => (
              <path key={k} d={WM[k].d} fill={color} fillRule={WM[k].eo ? "evenodd" : "nonzero"} transform={`translate(${WM[k].x} 0)`} />
            ))}
          </g>
        );
      })}
      <g transform="translate(0 114)" opacity={t(s, 12, 26)}>
        {EMP.map((e, i) => (
          <path key={i} d={e.d} fill={sub} fillRule="evenodd" transform={`translate(${e.x} 0)`} />
        ))}
      </g>
    </svg>
  );
};

const Selo: React.FC<{ f: number; start: number; size: number; frame?: string }> = ({ f, start, size, frame = C.laranja }) => {
  const p = t(f, start, start + 12, PESO);
  const scale = interpolate(p, [0, 0.6, 1], [1.4, 0.96, 1]);
  const rot = interpolate(p, [0, 0.6, 1], [-16, -5, -6]);
  return (
    <div style={{ width: size, height: size, opacity: Math.min(1, p * 2), transform: `scale(${scale}) rotate(${rot}deg)` }}>
      <svg viewBox="0 0 256 256" width="100%" height="100%">
        <path fill={frame} fillRule="evenodd" d="M128,4L252,112V252H4V112Z M128,30L232,121V232H24V121Z" />
        <g transform="translate(83 58) scale(0.3516)">
          <path d={NL} fill="#fff" /><path d={ND} fill="#fff" /><path d={CHIM} fill={C.laranja} /><path d={ROOF} fill={C.laranja} />
        </g>
        <g transform="translate(48 158) scale(0.3865)">
          {WM.map((w, k) => <path key={k} d={w.d} fill="#fff" fillRule={w.eo ? "evenodd" : "nonzero"} transform={`translate(${w.x} 0)`} />)}
        </g>
        <g transform="translate(48 204) scale(0.3865)">
          {EMP.map((e, i) => <path key={i} d={e.d} fill={C.lilas} fillRule="evenodd" transform={`translate(${e.x} 0)`} />)}
        </g>
      </svg>
    </div>
  );
};

const Grade: React.FC<{ f: number; color?: string }> = ({ f, color = "rgba(255,255,255,.055)" }) => (
  <AbsoluteFill
    style={{
      backgroundImage: `linear-gradient(${color} 2px,transparent 2px),linear-gradient(90deg,${color} 2px,transparent 2px)`,
      backgroundSize: "72px 72px",
      backgroundPosition: `${f * 0.4}px ${f * 0.4}px`,
    }}
  />
);

const Zap: React.FC<{ size: number; color: string }> = ({ size, color }) => (
  <svg viewBox="0 0 24 24" width={size} height={size}>
    <path fill={color} d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm-3.2 5.2c.3 0 .5 0 .7.5l.9 2.1c.1.2 0 .4-.1.6l-.6.7c-.1.2-.2.3 0 .6.6 1 1.4 1.8 2.4 2.4.3.2.4.1.6 0l.8-.9c.2-.2.4-.2.6-.1l2 .9c.3.1.4.3.4.5 0 .9-.6 1.9-1.7 2.1-1 .2-2.3 0-4.3-1.3-2.2-1.5-3.5-3.6-3.7-4.6-.3-1.3.4-2.5 1.2-3 .2-.1.4-.5.8-.5z" />
  </svg>
);

const Rise: React.FC<{ f: number; at: number; dy?: number; children: React.ReactNode; style?: React.CSSProperties }> = ({ f, at, dy = 60, children, style }) => {
  const p = t(f, at, at + 14);
  return <div style={{ opacity: p, transform: `translateY(${(1 - p) * dy}px)`, ...style }}>{children}</div>;
};

/* Painel de contato (fim dos dois anúncios) */
const Contato: React.FC<{ f: number; at: number; titulo: string }> = ({ f, at, titulo }) => {
  const p = t(f, at, at + 18, OBRA);
  return (
    <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: 760, background: C.laranja, transform: `translateY(${(1 - p) * 100}%)`, padding: "70px 90px 0", color: C.marinho }}>
      <Rise f={f} at={at + 8}><div style={{ font: `500 34px/1 ${MONO}`, letterSpacing: "0.14em", textTransform: "uppercase" }}>{titulo}</div></Rise>
      <Rise f={f} at={at + 12}>
        <div style={{ display: "flex", alignItems: "center", gap: 24, marginTop: 34, font: `800 116px/1 ${DISPLAY}`, whiteSpace: "nowrap" }}>
          <Zap size={96} color={C.marinho} />(22) 99727-7332
        </div>
      </Rise>
      <Rise f={f} at={at + 16}><div style={{ font: `600 40px/1.25 ${BODY}`, marginTop: 30 }}>@nardo_empreiteiro<br />Região dos Lagos – RJ</div></Rise>
      <div style={{ position: "absolute", right: 90, bottom: 110, display: "flex", alignItems: "flex-end", gap: 40 }}>
        <Rise f={f} at={at + 20}>
          <div style={{ background: "#fff", padding: 18, borderRadius: 10, width: 250 }}>
            <svg viewBox={`0 0 ${QR.n} ${QR.n}`} width="100%" shapeRendering="crispEdges"><path d={QR.d} fill={C.marinho} /></svg>
          </div>
        </Rise>
      </div>
      <div style={{ position: "absolute", left: 90, bottom: 100 }}>
        <Selo f={f} start={at + 26} size={250} frame={C.marinho} />
      </div>
    </div>
  );
};

/* ---------- Anúncio 1: Vai reformar? ---------- */

const SERVICOS = ["Reformas completas", "Alvenaria e ampliação", "Reboco e contrapiso", "Pisos e revestimentos", "Telhado e laje"];

export const AdReforma: React.FC = () => {
  const f = useCurrentFrame();
  // logo grande no centro -> sobe e encolhe para o topo
  const mv = t(f, 52, 72, OBRA);
  const logoScale = interpolate(mv, [0, 1], [1, 0.42]);
  const logoY = interpolate(mv, [0, 1], [560, 120]);
  const sai = t(f, 228, 240, ACEL); // título sai para dar lugar à lista
  const roofDraw = t(f, 66, 96, PESO);
  return (
    <AbsoluteFill style={{ background: C.marinho, fontFamily: BODY, overflow: "hidden" }}>
      <Grade f={f} />
      <div style={{ position: "absolute", left: 0, right: 0, top: logoY, display: "flex", justifyContent: "center", transform: `scale(${logoScale})`, transformOrigin: "50% 0%" }}>
        <div style={{ width: 620 }}>
          <div style={{ width: 380, height: 380, margin: "0 auto" }}><Simbolo f={f} start={4} /></div>
          <div style={{ marginTop: 50 }}><Wordmark f={f} start={26} /></div>
        </div>
      </div>
      {/* telhado gigante + título */}
      <div style={{ position: "absolute", left: 90, right: 90, top: 520, opacity: 1 - sai, transform: `translateY(${sai * -80}px)` }}>
        <svg viewBox="0 0 256 140" width="100%" style={{ overflow: "visible", opacity: Math.min(1, roofDraw * 2), transform: `translateY(${(1 - roofDraw) * -160}px)` }}>
          <path fill={C.laranja} d={ROOF} />
        </svg>
        <div style={{ marginTop: -40, font: `800 300px/.86 ${DISPLAY}`, color: "#fff", textTransform: "uppercase" }}>
          <Rise f={f} at={84} dy={120}>Vai</Rise>
          <Rise f={f} at={92} dy={120} style={{ fontSize: 196, lineHeight: 0.9 }}>reformar?</Rise>
        </div>
        <Rise f={f} at={110}><div style={{ marginTop: 34, font: `800 92px/1 ${DISPLAY}`, color: C.laranja, textTransform: "uppercase" }}>Mãos pra toda obra.</div></Rise>
      </div>
      {/* lista de serviços */}
      <div style={{ position: "absolute", left: 90, right: 90, top: 470, display: "grid", gap: 34 }}>
        <Rise f={f} at={236}><div style={{ font: `500 34px/1 ${MONO}`, letterSpacing: ".14em", color: C.laranja, textTransform: "uppercase" }}>Do contrapiso ao telhado</div></Rise>
        {SERVICOS.map((s, i) => {
          const p = t(f, 242 + i * 5, 258 + i * 5);
          return (
            <div key={s} style={{ display: "flex", alignItems: "center", gap: 30, opacity: p, transform: `translateX(${(1 - p) * -90}px)`, font: `800 80px/1 ${DISPLAY}`, color: "#fff", textTransform: "uppercase", whiteSpace: "nowrap" }}>
              <span style={{ width: 54, height: 14, background: C.laranja, flex: "none" }} />{s}
            </div>
          );
        })}
      </div>
      {f >= 228 && <Contato f={f} at={300} titulo="Orçamento sem compromisso" />}
    </AbsoluteFill>
  );
};

/* ---------- Anúncio 2: Fim de ano ---------- */

export const AdFimDeAno: React.FC = () => {
  const f = useCurrentFrame();
  const casa = t(f, 30, 50, PESO);
  const wipe = t(f, 168, 186, OBRA); // painel laranja cobre a tela
  return (
    <AbsoluteFill style={{ background: C.cal, fontFamily: BODY, overflow: "hidden", color: C.marinho }}>
      <Grade f={f} color="rgba(20,28,71,.06)" />
      {/* topo: marca pequena */}
      <div style={{ position: "absolute", left: 90, top: 110, width: 160, height: 160 }}><Simbolo f={f} start={0} n={C.marinho} /></div>
      {/* 2026 sob o telhado */}
      <div style={{ position: "absolute", left: 90, right: 90, top: 380 }}>
        <svg viewBox="0 0 256 140" width="100%" style={{ overflow: "visible", opacity: Math.min(1, casa * 2), transform: `translateY(${(1 - casa) * -200}px)` }}>
          <path fill={C.laranja} d={ROOF} />
        </svg>
        <Rise f={f} at={8} dy={100}>
          <div style={{ marginTop: -70, textAlign: "center", font: `800 360px/.9 ${DISPLAY}`, letterSpacing: "-0.01em" }}>2026</div>
        </Rise>
      </div>
      <div style={{ position: "absolute", left: 90, right: 90, top: 1180 }}>
        <Rise f={f} at={60}><div style={{ font: `500 36px/1 ${MONO}`, letterSpacing: ".14em", color: C.laranjaEsc, textTransform: "uppercase" }}>Fim de ano</div></Rise>
        <Rise f={f} at={66}><div style={{ marginTop: 26, font: `800 132px/.92 ${DISPLAY}`, textTransform: "uppercase" }}>Obrigado pela confiança</div></Rise>
        <Rise f={f} at={80}><div style={{ marginTop: 34, font: `500 48px/1.35 ${BODY}`, color: "#3B4166" }}>Cada obra que vocês abriram a porta pra gente fazer foi feita com o maior cuidado.</div></Rise>
      </div>
      {/* Boas festas */}
      <div style={{ position: "absolute", inset: 0, background: C.marinho, clipPath: `inset(${(1 - wipe) * 100}% 0 0 0)` }}>
        <Grade f={f} />
        <div style={{ position: "absolute", left: 90, right: 90, top: 420, color: "#fff" }}>
          <Rise f={f} at={182}><div style={{ font: `800 210px/.86 ${DISPLAY}`, textTransform: "uppercase" }}>Boas<br />festas</div></Rise>
          <Rise f={f} at={192}><div style={{ marginTop: 40, font: `800 120px/1 ${DISPLAY}`, color: C.laranja, textTransform: "uppercase" }}>e feliz 2027!</div></Rise>
          <Rise f={f} at={204}>
            <div style={{ marginTop: 70, display: "inline-flex", alignItems: "center", gap: 28, border: `5px solid ${C.laranja}`, borderRadius: 14, padding: "26px 38px" }}>
              <span style={{ font: `800 140px/.8 ${DISPLAY}`, color: C.laranja }}>JAN</span>
              <span style={{ font: `700 56px/1 ${DISPLAY}`, textTransform: "uppercase", letterSpacing: ".04em" }}>Agenda<br />aberta</span>
            </div>
          </Rise>
        </div>
        <div style={{ position: "absolute", right: 90, top: 140, width: 420 }}><Wordmark f={f} start={186} /></div>
      </div>
      {f >= 250 && <Contato f={f} at={276} titulo="Garanta sua data · orçamento grátis" />}
    </AbsoluteFill>
  );
};
