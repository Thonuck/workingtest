export function formatDate(value: string | null): string {
  if (!value) return "Kein Datum";
  const date = new Date(`${value}T00:00:00Z`);
  return new Intl.DateTimeFormat("de-DE", {
    day: "numeric",
    month: "long",
    year: "numeric",
    timeZone: "UTC",
  }).format(date);
}
