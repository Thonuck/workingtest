import { useMemo, useState } from "react";
import { Link } from "react-router-dom";
import type { Competition, Session } from "../api";
import { useApi } from "../useApi";
import { formatDate } from "../utils";

interface CompetitionResponse {
  competitions: Competition[];
}

interface Props {
  session: Session | null;
}

export default function CompetitionsPage({ session }: Props) {
  const { data, error, loading } = useApi<CompetitionResponse>(
    "/api/v1/competitions",
  );
  const [search, setSearch] = useState("");
  const competitions = useMemo(() => {
    const query = search.trim().toLocaleLowerCase("de");
    return (data?.competitions ?? []).filter((competition) =>
      [competition.name, competition.level, competition.location]
        .join(" ")
        .toLocaleLowerCase("de")
        .includes(query),
    );
  }, [data, search]);

  return (
    <>
      <section className="hero">
        <div className="hero-copy">
          <p className="eyebrow">Willkommen beim Workingtest</p>
          <h1>Alle Wettbewerbe auf einen Blick.</h1>
          <p className="hero-description">
            Entdecke Workingtests, Termine und veröffentlichte Ergebnisse.
          </p>
        </div>
        {session?.user && ["admin", "organizer"].includes(session.user.role) && (
          <a className="button button-primary" href="/wts/create_wt">
            Wettbewerb erstellen <span aria-hidden="true">+</span>
          </a>
        )}
      </section>

      <section className="content-section" aria-labelledby="competition-heading">
        <div className="section-heading">
          <div>
            <p className="eyebrow">Übersicht</p>
            <h2 id="competition-heading">Wettbewerbe</h2>
          </div>
          {!loading && !error && (
            <span className="count-label">
              {data?.competitions.length ?? 0} insgesamt
            </span>
          )}
        </div>

        <label className="search-field">
          <span className="sr-only">Wettbewerbe durchsuchen</span>
          <span className="search-icon" aria-hidden="true">⌕</span>
          <input
            type="search"
            value={search}
            onChange={(event) => setSearch(event.target.value)}
            placeholder="Name, Klasse oder Ort suchen"
          />
        </label>

        {loading && <p className="feedback" role="status">Wettbewerbe werden geladen …</p>}
        {error && (
          <div className="feedback feedback-error" role="alert">
            <p>Die Wettbewerbe konnten nicht geladen werden: {error}</p>
            <button className="button button-outline" onClick={() => window.location.reload()}>
              Erneut versuchen
            </button>
          </div>
        )}
        {!loading && !error && competitions.length === 0 && (
          <div className="empty-state">
            <span className="empty-icon" aria-hidden="true">◎</span>
            <h3>{data?.competitions.length ? "Keine Treffer" : "Noch keine Wettbewerbe"}</h3>
            <p>
              {data?.competitions.length
                ? "Passe den Suchbegriff an und versuche es erneut."
                : "Sobald ein Workingtest angelegt wurde, erscheint er hier."}
            </p>
          </div>
        )}

        {!loading && !error && competitions.length > 0 && (
          <div className="competition-grid">
            {competitions.map((competition) => (
              <article className="competition-card" key={competition.id}>
                <div className="card-topline">
                  <span className="level-badge">Klasse {competition.level}</span>
                  {competition.results_published && (
                    <span className="published-badge">
                      <span aria-hidden="true">●</span> Ergebnisse
                    </span>
                  )}
                </div>
                <h3>
                  <Link to={`/competitions/${competition.id}`}>{competition.name}</Link>
                </h3>
                <div className="competition-meta">
                  <span><span aria-hidden="true">⌖</span> {competition.location}</span>
                  <span><span aria-hidden="true">◷</span> {formatDate(competition.date)}</span>
                </div>
                <Link
                  className="card-link"
                  to={`/competitions/${competition.id}`}
                  aria-label={`${competition.name} ansehen`}
                >
                  Details ansehen <span aria-hidden="true">→</span>
                </Link>
              </article>
            ))}
          </div>
        )}
      </section>
    </>
  );
}
