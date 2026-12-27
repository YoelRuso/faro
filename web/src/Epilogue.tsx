import { cn } from "@/lib/utils";
import { attempts, ATTEMPTS, DIAGNOSES, MEAN_DOLLARS, MEAN_SECONDS } from "./results";

const REPOSITORY = "https://github.com/YoelRuso/faro";

const figures = [
  { value: `${DIAGNOSES.correct} de ${DIAGNOSES.total}`, label: "diagnósticos correctos, según un juez automático" },
  { value: `${MEAN_SECONDS} s`, label: "de media por investigación" },
  { value: `${MEAN_DOLLARS.toLocaleString("es-ES", { maximumFractionDigits: 4 })} $`, label: "de media por investigación" },
];

const links = [
  { text: "Código en GitHub", url: REPOSITORY },
  { text: "Por qué se decidió cada cosa", url: `${REPOSITORY}/tree/main/docs/decisiones` },
  { text: "Hecho por Joel Morera", url: "https://joelmorera.dev" },
];

/** What building the agent taught, and how good it is. */
export function Epilogue() {
  return (
    <section aria-labelledby="epilogue-title" className="mx-auto max-w-5xl px-4 py-24 lg:py-32">
      <h2
        id="epilogue-title"
        className="max-w-[20ch] text-3xl leading-[1.1] font-medium tracking-tight text-balance md:text-5xl"
      >
        A Faro no le faltaba cuidado. Le faltaba un dato
      </h2>
      <p className="mt-6 max-w-[56ch] text-lg text-pretty text-muted-foreground">
        En la avería 3 fallaban dos productos, y Faro nunca nombraba uno de ellos. Probamos dos arreglos, con cinco
        intentos cada uno
      </p>
      <dl className="mt-10 max-w-3xl">
        {attempts.map(({ change, correct }) => (
          <div key={change} className="flex flex-wrap items-center justify-between gap-x-8 gap-y-3 border-t py-5">
            <dt className="text-lg">{change}</dt>
            <dd className="flex items-center gap-4 tabular-nums">
              <span className="flex gap-2" aria-hidden="true">
                {Array.from({ length: ATTEMPTS }, (_, index) => (
                  <span
                    key={index}
                    className={cn(
                      "size-3.5 rounded-full border-2",
                      index < correct ? "border-primary bg-primary" : "border-muted-foreground/60",
                    )}
                  />
                ))}
              </span>
              <span className="w-28 text-right">
                Acierta {correct} de {ATTEMPTS}
              </span>
            </dd>
          </div>
        ))}
      </dl>

      <dl className="mt-20 grid gap-8 sm:grid-cols-3">
        {figures.map(({ value, label }) => (
          <div key={value} className="flex flex-col-reverse justify-end">
            <dt className="mt-1 max-w-[24ch] text-pretty text-muted-foreground">{label}</dt>
            <dd className="text-4xl font-medium tracking-tight tabular-nums">{value}</dd>
          </div>
        ))}
      </dl>
      <p className="mt-8 max-w-[60ch] text-pretty text-muted-foreground">
        Son diez averías de una tienda de prueba, con cinco intentos de cada una. En esta página ves siempre el primer
        intento, no el mejor
      </p>

      <ul className="mt-16 flex flex-wrap gap-x-8 gap-y-3 border-t pt-6">
        {links.map(({ text, url }) => (
          <li key={url}>
            <a href={url} className="underline decoration-muted-foreground/50 underline-offset-4 hover:decoration-foreground">
              {text}
            </a>
          </li>
        ))}
      </ul>
    </section>
  );
}
