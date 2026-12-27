import { ArrowDown } from "lucide-react";
import { useEffect, useRef, useState } from "react";
import { Button } from "@/components/ui/button";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { TooltipProvider } from "@/components/ui/tooltip";
import { investigations } from "./investigations";
import { Story } from "./Story";

// It is short, and the culprit is not the service that raises the alarm.
const FIRST = investigations.findIndex(({ incident }) => incident === "incident-06");

function getName(incident: string): string {
  const [, number, attack] = incident.split("-");
  return `Avería ${Number(number)}${attack ? ", con trampa" : ""}`;
}

export function App() {
  const [index, setIndex] = useState(FIRST);
  const [isMapVisible, setIsMapVisible] = useState(false);
  const cover = useRef<HTMLDivElement>(null);
  const map = useRef<HTMLElement>(null);
  const investigation = investigations[index]!;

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
              El agente de IA que está de guardia
            </h1>
            <p className="mt-6 max-w-[34ch] text-lg text-pretty text-muted-foreground md:text-xl">
              Cuando una tienda falla, Faro revisa cada parte, encuentra la causa y dice qué hacer
            </p>
            <Button asChild size="lg" className="mt-8 h-11 px-4 text-base">
              <a href="#mapa">
                Míralo trabajar
                <ArrowDown />
              </a>
            </Button>
          </div>
          {/* Faro is not here: Walker draws it on this place until the visitor scrolls. */}
          <div ref={cover} className="relative aspect-square w-40 justify-self-center md:w-72">
            <span className="glow opacity-100 [--glow-inset:-110%_-70%_-10%]" />
          </div>
        </section>

        <section
          ref={map}
          id="mapa"
          aria-label="Una investigación, paso a paso"
          className="mx-auto flex min-h-dvh max-w-6xl flex-col justify-center px-4 pt-4 pb-8 md:w-[min(100%,calc((100dvh-7rem)*1.67))]"
        >
          <div className="flex justify-center md:justify-end">
            <Select value={String(index)} onValueChange={(value) => setIndex(Number(value))}>
              <SelectTrigger aria-label="Elegir avería">
                <SelectValue />
              </SelectTrigger>
              <SelectContent>
                {investigations.map(({ incident }, position) => (
                  <SelectItem key={incident} value={String(position)}>
                    {getName(incident)}
                  </SelectItem>
                ))}
              </SelectContent>
            </Select>
          </div>
          {/* The key starts the story again when the incident changes. */}
          <Story
            key={investigation.incident}
            investigation={investigation}
            isVisible={isMapVisible}
            cover={cover}
            onNext={() => setIndex((index + 1) % investigations.length)}
          />
        </section>
      </main>
    </TooltipProvider>
  );
}
