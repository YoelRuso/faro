import { ArrowDown, ChevronLeft, ChevronRight } from "lucide-react";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Button } from "@/components/ui/button";
import { TooltipProvider } from "@/components/ui/tooltip";
import { getBrief } from "./brief";
import { CaseStrip } from "./CaseStrip";
import { Epilogue } from "./Epilogue";
import { investigations } from "./investigations";
import { Problem } from "./Problem";
import { INCIDENT } from "./problem";
import { Sky } from "./Sky";
import { Story } from "./Story";

// It is short, and the culprit is not the service that raises the alarm.
const FIRST = investigations.findIndex(({ incident }) => incident === INCIDENT);

export function App() {
  const [index, setIndex] = useState(FIRST);
  const [isMapVisible, setIsMapVisible] = useState(false);
  const cover = useRef<HTMLDivElement>(null);
  const stage = useRef<HTMLDivElement>(null);
  const spots = useMemo(() => ({ cover, stage }), []);
  const map = useRef<HTMLDivElement>(null);
  const investigation = investigations[index]!;
  const { sky } = getBrief(investigation);

  const [solved, setSolved] = useState<ReadonlySet<string>>(new Set());
  const markAsSolved = useCallback((incident: string) => setSolved((before) => new Set(before).add(incident)), []);

  /** Goes to another incident. After the last one comes the first. */
  function move(steps: number) {
    setIndex((index + steps + investigations.length) % investigations.length);
  }

  useEffect(() => {
    // The map is taller than some screens, so the middle of the screen decides.
    const observer = new IntersectionObserver(([entry]) => setIsMapVisible(entry!.isIntersecting), {
      rootMargin: "-20% 0px -79% 0px",
    });
    observer.observe(map.current!);
    return () => observer.disconnect();
  }, []);

  return (
    <TooltipProvider>
      <header className="absolute inset-x-0 top-0 z-30 flex items-center justify-between px-4 py-4 md:px-8">
        <p className="text-lg font-medium">Faro</p>
        <a
          href="https://github.com/YoelRuso/faro"
          className="text-sm text-muted-foreground underline-offset-4 hover:text-foreground hover:underline"
        >
          Código en GitHub
        </a>
      </header>
      {/* The light of the places on the edge must not make the page wider. */}
      <main className="overflow-x-clip">
        <section className="mx-auto grid min-h-dvh max-w-6xl content-center items-center gap-10 px-4 pt-20 pb-16 md:grid-cols-[1.4fr_1fr] md:px-8">
          <div>
            <h1 className="text-5xl leading-[1.04] font-medium tracking-tight text-balance md:text-7xl">
              El agente de{"\u00A0"}IA que está de{"\u00A0"}guardia
            </h1>
            <p className="mt-6 max-w-[34ch] text-lg text-pretty text-muted-foreground md:text-xl">
              Cuando una tienda falla, Faro revisa cada parte, encuentra la causa y dice qué hacer
            </p>
            <Button asChild size="lg" className="mt-8 h-11 px-4 text-base">
              <a href="#problema">
                Qué problema resuelve
                <ArrowDown />
              </a>
            </Button>
          </div>
          {/* Faro is not here: Walker draws it on this place. */}
          <div ref={cover} className="relative aspect-square w-40 justify-self-center md:w-72">
            <span className="glow opacity-100 [--glow-inset:-110%_-70%_-10%]" />
          </div>
        </section>

        <Problem stage={stage} />

        <section id="mapa" aria-label="Una investigación, paso a paso" className="relative isolate" data-sky={sky}>
          <Sky sky={sky} />
          <div
            ref={map}
            className="mx-auto flex min-h-dvh max-w-md flex-col justify-center px-4 py-3 lg:map-width lg:py-5"
          >
            <div className="relative">
              {/* The key starts the story again when the incident changes. */}
              <Story
                key={investigation.incident}
                investigation={investigation}
                count={`${index + 1} de ${investigations.length}`}
                isVisible={isMapVisible}
                spots={spots}
                onFound={markAsSolved}
                onNext={() => move(1)}
              />
              <div className="absolute inset-x-0 -top-2 flex justify-between lg:hidden">
                <Button variant="outline" size="icon-lg" aria-label="Avería anterior" onClick={() => move(-1)}>
                  <ChevronLeft />
                </Button>
                <Button variant="outline" size="icon-lg" aria-label="Avería siguiente" onClick={() => move(1)}>
                  <ChevronRight />
                </Button>
              </div>
            </div>
            <CaseStrip current={index} solved={solved} onSelect={setIndex} />
          </div>
        </section>
        <Epilogue />
      </main>
    </TooltipProvider>
  );
}
