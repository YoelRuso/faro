import { ArrowDown, Store } from "lucide-react";
import { memo, type ReactNode, type RefObject, useEffect, useRef, useState } from "react";
import { cn } from "@/lib/utils";
import { useMediaQuery } from "./hooks/useMediaQuery";
import lines from "./log-lines.json";
import { between, FARO_SECONDS, formatMinutes, getMoment, LINES, type Moment, READING_MINUTES, SCENES } from "./problem";

/** What Faro solves, told while the visitor scrolls: it is your shop, and it is your turn. */
export function Problem({ stage }: { stage: RefObject<HTMLDivElement | null> }) {
  const section = useRef<HTMLElement>(null);
  const { scene, progress } = useMoment(section);
  // The wall grows, covers everything, and goes dark when Faro arrives.
  const wall = scene < 2 ? 0 : scene === 2 ? 0.1 + progress * 0.6 : 0.7 + (scene === 3 ? between(progress, 0, 0.4) * 0.3 : 0.3);
  const wallOpacity = scene === 3 ? 0.5 + progress * 0.35 : scene === 4 ? 0.85 - between(progress, 0.1, 0.45) * 0.78 : 0.5;

  return (
    <section ref={section} id="problema" aria-label="Qué problema resuelve" style={{ height: `${SCENES * 85 + 100}svh` }}>
      <div className="sticky top-0 h-svh overflow-clip">
        <div
          className="absolute inset-0 transition-opacity duration-200"
          style={{ clipPath: `inset(0 0 ${(1 - wall) * 100}% 0)`, opacity: wall && wallOpacity }}
          aria-hidden="true"
        >
          <Wall />
        </div>

        <Scene isOn={scene === 0} note="Cada punto es una compra">
          <Words lit={1}>Imagina que tienes una tienda online</Words>
          <Purchases sold={scene === 0 ? 0.3 + progress : 1} failed={0} />
        </Scene>
        <Scene isOn={scene === 1} note="Y a esa hora te toca a ti arreglarlo">
          <Words lit={between(progress, 0, 0.45)}>Es la 01:37 y las compras empiezan a fallar</Words>
          <Purchases sold={1} failed={between(progress, 0.2, 0.8)} />
        </Scene>
        <Scene isOn={scene === 2} note="Cada parte de la tienda apunta todo lo que hace">
          <Words lit={between(progress, 0, 0.45)}>El fallo está escondido entre miles de líneas</Words>
          <Figure final={`${LINES.toLocaleString("es-ES")} líneas`}>
            {Math.round(LINES * between(progress, 0, 0.4)).toLocaleString("es-ES")} líneas
          </Figure>
        </Scene>
        <Scene isOn={scene === 3} note="Y mientras lees, nadie puede comprar">
          <Words lit={between(progress, 0, 0.45)}>A una línea por segundo, tardarías casi 6 horas</Words>
          <Figure final={formatMinutes(READING_MINUTES)}>
            {formatMinutes(Math.round(READING_MINUTES * between(progress, 0, 0.4)))}
          </Figure>
        </Scene>
        <Scene isOn={scene === 4} note="Pasó de verdad, en nuestra tienda de prueba">
          <Words lit={between(progress, 0.2, 0.6)}>{`Faro lo encontró en ${FARO_SECONDS} segundos`}</Words>
          {/* Walker draws Faro on this place. */}
          <div ref={stage} className="relative mt-10 size-32 md:size-44">
            <span
              className="glow [--glow-inset:-110%_-80%_-10%]"
              style={{ opacity: scene === 4 ? between(progress, 0.3, 0.5) : 0 }}
            />
          </div>
        </Scene>

        <a
          href="#mapa"
          className={cn(
            "absolute inset-x-0 bottom-5 mx-auto w-fit rounded-md bg-background px-3 py-1 text-sm text-muted-foreground underline-offset-4 hover:text-foreground hover:underline",
            scene === SCENES - 1 && "flex items-center gap-1.5 text-base text-foreground",
          )}
        >
          {scene === SCENES - 1 ? "Mira cómo lo hizo" : "Saltar al mapa"}
          {scene === SCENES - 1 && <ArrowDown className="size-4" />}
        </a>
      </div>
    </section>
  );
}

function useMoment(section: RefObject<HTMLElement | null>): Moment {
  const [moment, setMoment] = useState<Moment>({ scene: 0, progress: 0 });
  useEffect(() => {
    function update() {
      const { top, height } = section.current!.getBoundingClientRect();
      setMoment(getMoment(-top, height, window.innerHeight));
    }
    update();
    window.addEventListener("scroll", update, { passive: true });
    window.addEventListener("resize", update);
    return () => {
      window.removeEventListener("scroll", update);
      window.removeEventListener("resize", update);
    };
  }, [section]);
  return moment;
}

function Scene({ isOn, note, children }: { isOn: boolean; note: string; children: ReactNode }) {
  return (
    <div
      className={cn(
        "absolute inset-0 flex flex-col items-center justify-center px-6 pb-10 text-center transition-opacity duration-300",
        !isOn && "opacity-0",
      )}
    >
      {children}
      <p className="mt-6 text-lg text-pretty text-muted-foreground md:text-xl">{note}</p>
    </div>
  );
}

/** A sentence whose words light up one after another. */
function Words({ lit, children }: { lit: number; children: string }) {
  const isStill = useMediaQuery("(prefers-reduced-motion: reduce)");
  const words = children.split(" ");
  return (
    <h2 className="max-w-[17ch] text-4xl leading-[1.08] font-medium tracking-tight text-balance md:text-6xl">
      {words.map((word, index) => (
        <span
          key={index}
          className="transition-opacity duration-300"
          style={{ opacity: isStill || lit * words.length > index ? 1 : 0.18 }}
        >
          {word}{" "}
        </span>
      ))}
    </h2>
  );
}

const PURCHASES = 10;

function Purchases({ sold, failed }: { sold: number; failed: number }) {
  return (
    <div className="mt-10 flex items-center gap-2.5 md:gap-4" aria-hidden="true">
      {Array.from({ length: PURCHASES }, (_, index) => {
        // The ones next to the shop are the first to arrive and to fail.
        const order = PURCHASES - 1 - index;
        return (
          <span
            key={index}
            className={cn(
              "size-2.5 rounded-full transition duration-300 md:size-3.5",
              sold * PURCHASES > order ? "opacity-100" : "-translate-x-6 opacity-0",
              failed * PURCHASES > order ? "bg-destructive" : "bg-foreground",
            )}
          />
        );
      })}
      <span className="ml-1 grid size-14 place-items-center rounded-2xl border bg-card md:size-16">
        <Store strokeWidth={1.5} className="size-7" />
      </span>
    </div>
  );
}

/** A number that grows. Screen readers only get the last one. */
function Figure({ final, children }: { final: string; children: ReactNode }) {
  return (
    <p className="mt-8 text-3xl text-destructive tabular-nums md:text-5xl">
      <span className="sr-only">{final}</span>
      <span aria-hidden="true">{children}</span>
    </p>
  );
}

/** Real lines of the logs of incident-06, from just before the first error.

    There are as many columns as fit, and enough lines to fill them on a 4K screen. */
const Wall = memo(function Wall() {
  return (
    <div className="wall h-full columns-[23rem] gap-8 overflow-clip px-4 text-xs leading-5 [column-fill:auto]">
      {lines.map(({ time, service, level, message }, index) => (
        <p key={index} className={cn("truncate", level === "ERROR" ? "text-destructive" : "text-muted-foreground")}>
          {time} {service} {level} {message}
        </p>
      ))}
    </div>
  );
});
