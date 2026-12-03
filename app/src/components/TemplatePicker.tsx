import { useQuery } from "@tanstack/react-query";
import { CheckCircle2, Eye, X } from "lucide-react";
import { useEffect, useRef, useState } from "react";
import { useTranslation } from "react-i18next";
import { api } from "../lib/api";
import type { EmailTemplate, TemplateId } from "../lib/types";
import { cn } from "../lib/utils";
import { Alert, Button, Spinner } from "./ui";

const EMAIL_WIDTH = 800;

/** The whole email scaled down to the width of its card. */
function Thumbnail({ html }: { html: string }) {
  const box = useRef<HTMLDivElement>(null);
  const [scale, setScale] = useState(0.25);
  useEffect(() => {
    const el = box.current;
    if (!el) return;
    const observer = new ResizeObserver(() => setScale(el.clientWidth / EMAIL_WIDTH));
    observer.observe(el);
    return () => observer.disconnect();
  }, []);
  return (
    <div ref={box} dir="ltr" className="pointer-events-none relative h-56 overflow-hidden rounded-lg border border-line bg-white">
      <iframe title="template" tabIndex={-1} srcDoc={html} sandbox=""
        className="absolute left-0 top-0 origin-top-left border-0"
        style={{ width: EMAIL_WIDTH, height: 1100, transform: `scale(${scale})` }} />
    </div>
  );
}

export function TemplatePicker({ value, title, branding, onChange }: {
  value: TemplateId; title: string; branding: boolean; onChange: (id: TemplateId) => void;
}) {
  const { t } = useTranslation();
  const [open, setOpen] = useState<EmailTemplate | null>(null);
  const { data, error, isLoading } = useQuery({
    queryKey: ["email-templates", title, branding], queryFn: () => api.emailTemplates(title, branding),
    staleTime: Infinity, placeholderData: (previous) => previous,
  });

  useEffect(() => {
    if (!open) return;
    const close = (e: KeyboardEvent) => e.key === "Escape" && setOpen(null);
    window.addEventListener("keydown", close);
    return () => window.removeEventListener("keydown", close);
  }, [open]);

  if (isLoading) return <Spinner label={t("common.loading")} />;
  if (error) return <Alert kind="error">{(error as Error).message}</Alert>;

  return (
    <>
      <div className="grid gap-3 sm:grid-cols-2 xl:grid-cols-4">
        {data?.map((tpl) => {
          const selected = tpl.id === value;
          return (
            <div key={tpl.id}
              className={cn("rounded-xl border p-2.5 transition-all", selected ? "border-primary bg-primary/10 shadow-glow" : "border-line bg-surface2 hover:border-primary/60")}>
              <button type="button" aria-pressed={selected} onClick={() => onChange(tpl.id)} className="block w-full text-start">
                <Thumbnail html={tpl.html} />
                <span className="mt-2 flex items-center gap-1.5 font-semibold">
                  {t(`profile.templates.${tpl.id}.name`)}
                  {selected && <CheckCircle2 className="h-4 w-4 text-primary" />}
                </span>
                <span className="block text-xs text-muted">{t(`profile.templates.${tpl.id}.hint`)}</span>
              </button>
              <Button variant="ghost" size="sm" className="mt-1.5" icon={<Eye className="h-4 w-4" />} onClick={() => setOpen(tpl)}>
                {t("profile.templateView")}
              </Button>
            </div>
          );
        })}
      </div>
      {open && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/70 p-6" onClick={() => setOpen(null)}>
          <div className="flex h-full w-full max-w-4xl flex-col rounded-xl border border-line bg-surface p-4" onClick={(e) => e.stopPropagation()}>
            <div className="mb-3 flex flex-wrap items-center gap-2">
              <h3 className="flex-1 font-semibold">{t(`profile.templates.${open.id}.name`)}</h3>
              <Button variant="primary" size="sm" onClick={() => { onChange(open.id); setOpen(null); }}>{t("profile.templateUse")}</Button>
              <Button variant="ghost" size="sm" icon={<X className="h-4 w-4" />} onClick={() => setOpen(null)}>{t("profile.templateClose")}</Button>
            </div>
            <iframe title="template preview" srcDoc={open.html} sandbox="" className="min-h-0 w-full flex-1 rounded-lg border border-line bg-white" />
            <p className="mt-2 text-xs text-muted">{t("profile.templateSample")}</p>
          </div>
        </div>
      )}
    </>
  );
}
