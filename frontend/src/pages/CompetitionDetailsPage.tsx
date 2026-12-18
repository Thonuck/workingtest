import { Link, useParams } from "react-router-dom";
import type { Competition, Session } from "../api";
import { useApi } from "../useApi";
import { formatDate } from "../utils";

interface CompetitionResponse {
  competition: Competition;
}

interface Props {
  session: Session | null;
}

export default function CompetitionDetailsPage({ session }: Props) {
  const { competitionId } = useParams();
  const { data, error, loading } = useApi<CompetitionResponse>(
    `/api/v1/competitions/${competitionId}`,
  );

  if (loading) return <p className="feedback" role="status">Wettbewerb wird geladen …</p>;
  if (error || !data) {
    return (
      <section className="feedback feedback-error" role="alert">
        <p>Der Wettbewerb konnte nicht geladen werden: {error ?? "Keine Daten verfügbar."}</p>
        <Link className="button button-outline" to="/">Zur Übersicht</Link>
      </section>
    );
  }

  const { competition } = data;
  const role = session?.user?.role;
  const canManageExercises = Boolean(
    role && ["admin", "organizer", "helper"].includes(role),
  );
  const canViewStarters = Boolean(role && ["admin", "coach"].includes(role));

  return (
    <>
      <Link className="back-link" to="/">← Zur Wettbewerbsübersicht</Link>
      <section className="details-hero">
        <div>
          <p className="eyebrow">Wettbewerbsdetails</p>
          <h1>{competition.name}</h1>
          <span className="level-badge">Klasse {competition.level}</span>
        </div>
        {competition.results_published && (
          <span className="published-badge published-badge-large">
            <span aria-hidden="true">●</span> Ergebnisse veröffentlicht
          </span>
        )}
      </section>

      <section className="details-layout">
        <div className="details-card">
          <h2>Informationen</h2>
          <dl className="details-list">
            <div><dt>Ort</dt><dd>{competition.location}</dd></div>
            <div><dt>Datum</dt><dd>{formatDate(competition.date)}</dd></div>
            <div><dt>Klasse</dt><dd>{competition.level}</dd></div>
            <div>
              <dt>Ergebnisse</dt>
              <dd>{competition.results_published ? "Veröffentlicht" : "Noch nicht veröffentlicht"}</dd>
            </div>
          </dl>
        </div>

        <aside className="details-card actions-card">
          <h2>Zum Wettbewerb</h2>
          <p>Öffne die vorhandenen Verwaltungs- und Ergebnisansichten.</p>
          {canManageExercises && (
            <a className="action-row" href={`/exercises/wt/${competition.id}`}>
              <span><strong>Aufgaben</strong><small>Aufgaben und Punkte verwalten</small></span>
              <span aria-hidden="true">→</span>
            </a>
          )}
          {canViewStarters && (
            <a className="action-row" href={`/starters/${competition.id}`}>
              <span><strong>Starterliste</strong><small>Angemeldete Starter ansehen</small></span>
              <span aria-hidden="true">→</span>
            </a>
          )}
          <a className="action-row" href={`/exercises/results/${competition.id}`}>
            <span><strong>Ergebnisse</strong><small>Rangliste und Punktestand</small></span>
            <span aria-hidden="true">→</span>
          </a>
        </aside>
      </section>
    </>
  );
}
