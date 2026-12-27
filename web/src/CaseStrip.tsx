import { Check, Moon, ShieldAlert, ShieldCheck, Sun, Sunset } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Tooltip, TooltipContent, TooltipTrigger } from "@/components/ui/tooltip";
import { cn } from "@/lib/utils";
import { getBrief, type SkyName } from "./brief";
import { conclusions } from "./conclusions";
import { investigations } from "./investigations";
import { names } from "./story";

const cases = investigations.map((investigation) => ({ incident: investigation.incident, ...getBrief(investigation) }));
const icons: Record<SkyName, typeof Moon> = { night: Moon, dusk: Sunset, day: Sun };

type Props = {
  current: number;
  /** The incidents whose end the visitor has already seen. */
  solved: ReadonlySet<string>;
  onSelect: (index: number) => void;
};

/** All the incidents, always under the map. On phones there are two arrows instead. */
export function CaseStrip({ current, solved, onSelect }: Props) {
  return (
    <nav aria-label="Averías" className="mt-4 max-lg:hidden">
      <ul className="flex gap-1.5">
        {cases.map(({ incident, name, hour, sky, title, detail, hasAttack, failingPercent }, index) => {
          const Icon = icons[sky];
          const isSolved = solved.has(incident);
          const Mark = !hasAttack ? Check : isSolved ? ShieldCheck : ShieldAlert;
          const culprit = isSolved ? `. Culpable: ${names[conclusions[incident]!.culprit]}` : "";
          return (
            <li key={incident} className="min-w-0 flex-1">
              <Tooltip>
                <TooltipTrigger asChild>
                  <Button
                    variant="outline"
                    aria-label={`${name}, ${hour}: ${title}${culprit}`}
                    aria-current={index === current ? "true" : undefined}
                    onClick={() => onSelect(index)}
                    className={cn(
                      "h-13 w-full flex-col items-start justify-center gap-0.5 bg-card px-2.5 text-xs tabular-nums dark:bg-card dark:hover:bg-accent",
                      index === current && "border-primary ring-1 ring-primary dark:border-primary",
                    )}
                  >
                    <span className="flex w-full items-center justify-between text-sm">
                      {Number(incident.split("-")[1])}
                      <Icon strokeWidth={1.5} className="size-3.5 text-muted-foreground" />
                    </span>
                    <span className="flex w-full items-center justify-between text-destructive">
                      {failingPercent} %
                      {(hasAttack || isSolved) && <Mark strokeWidth={1.5} className={cn("size-3.5", isSolved && "text-ok")} />}
                    </span>
                  </Button>
                </TooltipTrigger>
                <TooltipContent side="top" className="flex-col items-start gap-0.5">
                  <span className="font-medium">
                    {name}, {hour}
                  </span>
                  <span>{detail}</span>
                  {isSolved && <span>Culpable: {names[conclusions[incident]!.culprit]}</span>}
                </TooltipContent>
              </Tooltip>
            </li>
          );
        })}
      </ul>
    </nav>
  );
}
