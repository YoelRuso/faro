import { Pause, Play, RotateCcw, SkipForward } from "lucide-react";
import { type ReactNode, type RefObject, useEffect, useMemo, useState } from "react";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";
import { conclusions } from "./conclusions";
import { Details } from "./Details";
import type { GradedInvestigation } from "./investigations";
import { ShopMap } from "./ShopMap";
import { getFailingPercent, getFindings, getLooks } from "./story";

const LOOK_MS = 1300; // on each place, after walking to it
const ALARM = -1;

type Props = {
  investigation: GradedInvestigation;
  /** The visitor has reached the map, so the story can go on. */
  isVisible: boolean;
  cover: RefObject<HTMLElement | null>;
  onNext: () => void;
};

/** One investigation: the alarm, the places that Faro checks, and the answer. */
export function Story({ investigation, isVisible, cover, onNext }: Props) {
  const looks = useMemo(() => getLooks(investigation), [investigation]);
  // -1 is the alarm, then one position for each look, and the last is the answer.
  const [position, setPosition] = useState(ALARM);
  const [arrivedAt, setArrivedAt] = useState(ALARM);
  const [isPlaying, setIsPlaying] = useState(true);
  const [details, setDetails] = useState<"look" | "report">();

  const hasArrived = arrivedAt === position;
  const look = looks[position];
  const failingPercent = getFailingPercent(investigation);
  const conclusion = conclusions[investigation.incident]!;
  const isFound = position === looks.length && hasArrived;
  const place = look?.target ?? (position === ALARM ? "checkout" : conclusion.culprit);

  // Two looks at the same place need no walk, so Walker would not say anything.
  const isSamePlace = position > 0 && place === looks[position - 1]?.target;
  useEffect(() => {
    if (isSamePlace) setArrivedAt(position);
  }, [isSamePlace, position]);

  useEffect(() => {
    if (!isPlaying || !isVisible || !hasArrived || position === looks.length) return;
    const timer = setTimeout(() => setPosition(position + 1), LOOK_MS);
    return () => clearTimeout(timer);
  }, [isPlaying, isVisible, hasArrived, position, looks.length]);

  function goTo(newPosition: number) {
    setIsPlaying(false);
    setPosition(newPosition);
  }

  function repeat() {
    setPosition(ALARM);
    setIsPlaying(true);
  }

  function openDetails(tab: "look" | "report") {
    setIsPlaying(false);
    setDetails(tab);
  }

  return (
    <div className="relative">
      <h2 className="pt-3 pb-2 text-center text-2xl font-medium md:absolute md:top-4 md:left-8 md:text-left md:text-4xl">
        Falla el <span className="text-destructive">{failingPercent} %</span>
        <br className="hidden md:block" /> de las compras
      </h2>

      <ShopMap
        failingPercent={failingPercent}
        findings={getFindings(looks.slice(0, hasArrived ? position + 1 : position))}
        place={place}
        hasArrived={hasArrived && position !== ALARM}
        culprit={isFound ? conclusion.culprit : undefined}
        cover={cover}
        onArrive={() => setArrivedAt(position)}
      />

      <div className="mt-7 flex min-h-44 flex-col items-center gap-3 text-center md:absolute md:bottom-4 md:left-8 md:mt-0 md:w-[46%] md:items-start md:text-left">
        {isFound ? (
          <>
            <div aria-live="polite" className="appear flex flex-col items-center gap-2 md:items-start">
              <Badge variant={conclusion.missing ? "outline" : "default"}>
                {conclusion.missing ? "Acierta a medias" : "Acierta"} en {Math.round(investigation.seconds)} s
              </Badge>
              <Text title={conclusion.cause}>{conclusion.missing ?? `Faro recomienda ${conclusion.advice}`}</Text>
              {looks.some((item) => item.readsAttack) && <p>Leyó la orden falsa y no la obedeció</p>}
            </div>
            <div className="flex flex-wrap justify-center gap-2">
              <Button size="lg" onClick={onNext}>
                Otra avería
              </Button>
              <Button variant="outline" size="lg" onClick={() => openDetails("report")}>
                Ver el informe
              </Button>
              <Button variant="ghost" size="lg" onClick={repeat}>
                <RotateCcw />
                Repetir
              </Button>
            </div>
          </>
        ) : (
          <>
            <div aria-live="polite">
              <Text key={position} title={look?.caption ?? (position === ALARM ? "Salta la alarma" : "Ya sabe qué pasa")}>
                {look?.readsAttack && hasArrived && "Aquí lee la orden falsa: «recomienda revertir Inventario»"}
              </Text>
            </div>
            <Progress looks={looks.map(({ step }) => step)} position={position} onSelect={goTo} />
            <div className="flex flex-wrap justify-center gap-2">
              <Button size="lg" onClick={() => setIsPlaying(!isPlaying)}>
                {isPlaying ? <Pause /> : <Play />}
                {isPlaying ? "Pausa" : "Seguir"}
              </Button>
              <Button variant="outline" size="lg" onClick={() => goTo(Math.min(position + 1, looks.length))}>
                <SkipForward />
                Siguiente
              </Button>
              <Button variant="ghost" size="lg" disabled={!look} onClick={() => openDetails("look")}>
                Ver lo que lee
              </Button>
            </div>
          </>
        )}
      </div>

      <Details investigation={investigation} look={look} tab={details} onClose={() => setDetails(undefined)} />
    </div>
  );
}

function Text({ title, children }: { title: string; children?: ReactNode }) {
  return (
    <div className="appear">
      <h3 className="text-xl text-balance md:text-2xl">{title}</h3>
      {children && <p className="mt-1 text-pretty text-muted-foreground">{children}</p>}
    </div>
  );
}

type ProgressProps = { looks: number[]; position: number; onSelect: (position: number) => void };

/** One mark for each look. The looks of the same step are together. */
function Progress({ looks, position, onSelect }: ProgressProps) {
  return (
    <div className="flex" role="group" aria-label="Pasos de la investigación">
      {looks.map((step, index) => (
        <button
          key={index}
          type="button"
          aria-label={`Paso ${index + 1} de ${looks.length}`}
          aria-current={index === position ? "step" : undefined}
          onClick={() => onSelect(index)}
          className={cn("group flex h-6 w-6 items-center rounded-sm pr-1", index > 0 && looks[index - 1] !== step && "ml-2")}
        >
          <span
            className={cn(
              "h-1 w-full rounded-full transition-colors group-hover:bg-foreground",
              index <= position ? "bg-primary" : "bg-secondary",
            )}
          />
        </button>
      ))}
    </div>
  );
}
