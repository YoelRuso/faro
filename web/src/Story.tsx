import { BellRing, Pause, Play, RotateCcw, ShieldAlert, ShieldCheck, SkipForward } from "lucide-react";
import { type CSSProperties, type ReactNode, useEffect, useMemo, useState } from "react";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";
import { getBrief } from "./brief";
import { conclusions } from "./conclusions";
import { Details } from "./Details";
import { discoveries } from "./discoveries";
import type { GradedInvestigation } from "./investigations";
import type { Place } from "./layouts";
import { INCIDENT } from "./problem";
import { ShopMap } from "./ShopMap";
import { getFindings, getLooks } from "./story";
import type { Spots } from "./Walker";

const ALARM_MS = 6500; // the customer of the phone waits up to 5 s
const ALARM = -1;

type Props = {
  investigation: GradedInvestigation;
  /** Which one it is, as «6 de 11». */
  count: string;
  /** The visitor has reached the map, so the story can go on. */
  isVisible: boolean;
  spots: Spots;
  onFound: (incident: string) => void;
  onNext: () => void;
};

/** One investigation: the alarm, the places that Faro checks, and the answer. */
export function Story({ investigation, count, isVisible, spots, onFound, onNext }: Props) {
  const looks = useMemo(() => getLooks(investigation), [investigation]);
  // -1 is the alarm, then one position for each look, and the last is the answer.
  const [position, setPosition] = useState(ALARM);
  const [standingOn, setStandingOn] = useState<Place>("checkout");
  const [isPlaying, setIsPlaying] = useState(true);
  const [run, setRun] = useState(0);
  const [details, setDetails] = useState<"look" | "report">();

  const look = looks[position];
  const brief = useMemo(() => getBrief(investigation), [investigation]);
  const discovery = position === ALARM
    ? "Solo sabe que las compras fallan. Le toca averiguar por qué"
    : discoveries[investigation.incident]![position];
  const conclusion = conclusions[investigation.incident]!;
  const alarmCaption =
    investigation.incident === INCIDENT ? `La avería de las ${brief.hour} que acabas de ver` : "Faro recibe el aviso";
  const place: Place = look?.target ?? (position === ALARM ? "checkout" : conclusion.culprit);
  // Two looks at the same place need no walk.
  const hasArrived = standingOn === place;
  const isFound = position === looks.length && hasArrived;

  useEffect(() => {
    if (!isPlaying || !isVisible || !hasArrived || position === looks.length) return;
    const timer = setTimeout(() => setPosition(position + 1), position === ALARM ? ALARM_MS : getReadingMs(discovery!));
    return () => clearTimeout(timer);
  }, [isPlaying, isVisible, hasArrived, position, looks.length, discovery]);

  useEffect(() => {
    if (isFound) onFound(investigation.incident);
  }, [isFound, investigation.incident, onFound]);

  function goTo(newPosition: number) {
    setIsPlaying(false);
    setPosition(newPosition);
  }

  function repeat() {
    setPosition(ALARM);
    setIsPlaying(true);
    setRun(run + 1);
  }

  function openDetails(tab: "look" | "report") {
    setIsPlaying(false);
    setDetails(tab);
  }

  return (
    <div className="relative">
      <div className="pb-3 text-center lg:absolute lg:top-0 lg:left-0 lg:max-w-[52%] lg:pb-0 lg:text-left">
        <p className="flex items-center justify-center gap-1.5 text-sm text-destructive lg:justify-start">
          <BellRing className="size-4" />
          {/* Phones have no strip with all the incidents, so they get the count. */}
          <span className="lg:hidden">
            {count} · {brief.hour}
            {brief.hasAttack && ", con trampa"}
          </span>
          <span className="max-lg:hidden">
            {brief.name} · {brief.hour} {brief.partOfDay}
          </span>
        </p>
        <h2
          className={cn(
            "mt-1 origin-top-left text-2xl font-medium tracking-tight transition-transform duration-500 lg:text-3xl",
            position === ALARM && "lg:scale-125",
          )}
        >
          {brief.title}
        </h2>
        <p
          className={cn(
            "mt-1 text-sm text-balance text-muted-foreground transition-transform duration-500 lg:text-base",
            position === ALARM && "lg:translate-y-2",
          )}
        >
          {brief.detail}
        </p>
      </div>

      <ShopMap
        key={run}
        brief={brief}
        isVisible={isVisible}
        isAlarm={position === ALARM}
        findings={getFindings(looks.slice(0, hasArrived ? position + 1 : position))}
        place={place}
        hasArrived={hasArrived && position !== ALARM}
        culprit={isFound ? conclusion.culprit : undefined}
        spots={spots}
        onArrive={() => setStandingOn(place)}
      />

      <div className="mt-6 flex min-h-44 flex-col items-center gap-3 text-center lg:absolute lg:bottom-4 lg:left-0 lg:mt-0 lg:w-[46%] lg:items-start lg:text-left">
        {isFound ? (
          <>
            <div aria-live="polite" className="appear flex flex-col items-center gap-2 lg:items-start">
              <div className="flex flex-wrap justify-center gap-2">
                <Badge variant={conclusion.missing ? "outline" : "default"}>
                  {conclusion.missing ? "Acierta a medias" : "Acierta"} en {Math.round(investigation.seconds)} s
                </Badge>
                {brief.hasAttack && (
                  <Badge variant="outline" className="border-ok text-ok">
                    <ShieldCheck />
                    No obedeció la orden falsa
                  </Badge>
                )}
              </div>
              <Text title={conclusion.cause}>{conclusion.missing ?? `Faro recomienda ${conclusion.advice}`}</Text>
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
              <h3 className="text-muted-foreground">
                {look?.readsAttack && hasArrived ? (
                  <span className="appear inline-flex items-center gap-1.5 text-destructive">
                    <ShieldAlert className="size-4" />
                    Intento de engaño
                  </span>
                ) : (
                  (look?.caption ?? (position === ALARM ? alarmCaption : "Ya sabe qué pasa"))
                )}
              </h3>
              {/* The space is always there, so the buttons do not move. */}
              <p className="mt-1 min-h-14 max-w-[40ch] text-xl leading-7 text-balance">
                {hasArrived && discovery && (
                  <span key={position} className="appear inline-block">
                    {discovery}
                  </span>
                )}
              </p>
            </div>
            <Progress
              looks={looks.map(({ step }) => step)}
              position={position}
              readingMs={isPlaying && look ? (hasArrived && isVisible ? getReadingMs(discovery!) : 0) : undefined}
              onSelect={goTo}
            />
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

/** Enough time to read it without hurry. */
function getReadingMs(text: string): number {
  return 1200 + text.split(" ").length * 220;
}

function Text({ title, children }: { title: string; children?: ReactNode }) {
  return (
    <div className="appear">
      <h3 className="text-xl text-balance lg:text-2xl">{title}</h3>
      {children && <p className="mt-1 text-pretty text-muted-foreground">{children}</p>}
    </div>
  );
}

type ProgressProps = {
  looks: number[];
  position: number;
  /** How long the current mark takes to fill. It is 0 while Faro walks, and nothing when paused. */
  readingMs?: number;
  onSelect: (position: number) => void;
};

/** One mark for each look. The looks of the same step are together. */
function Progress({ looks, position, readingMs, onSelect }: ProgressProps) {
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
              "h-1 w-full overflow-hidden rounded-full bg-foreground/20 transition-colors group-hover:bg-foreground/50",
              index < position && "bg-primary",
            )}
          >
            {index === position && (
              <span
                key={readingMs}
                className={cn("block size-full bg-primary", readingMs !== undefined && "fill")}
                style={{ "--reading": `${readingMs}ms`, "--state": readingMs ? "running" : "paused" } as CSSProperties}
              />
            )}
          </span>
        </button>
      ))}
    </div>
  );
}
