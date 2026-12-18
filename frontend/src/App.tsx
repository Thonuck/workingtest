import { useEffect, useState } from "react";
import { Link, Navigate, Route, Routes } from "react-router-dom";
import type { Session } from "./api";
import { getJson } from "./api";
import CompetitionDetailsPage from "./pages/CompetitionDetailsPage";
import CompetitionsPage from "./pages/CompetitionsPage";

export default function App() {
  const [session, setSession] = useState<Session | null>(null);
  const [sessionError, setSessionError] = useState<string | null>(null);

  useEffect(() => {
    const controller = new AbortController();
    getJson<Session>("/api/v1/session", controller.signal)
      .then(setSession)
      .catch((requestError: unknown) => {
        if (!controller.signal.aborted) {
          setSessionError(
            requestError instanceof Error
              ? requestError.message
              : "Der Anmeldestatus konnte nicht geladen werden.",
          );
        }
      });
    return () => controller.abort();
  }, []);

  return (
    <div className="app-shell">
      <header className="site-header">
        <div className="header-inner">
          <Link className="brand" to="/" aria-label="Workingtest Übersicht">
            <span className="brand-mark" aria-hidden="true">W</span>
            <span>Workingtest</span>
          </Link>
          <nav aria-label="Hauptnavigation">
            <Link to="/">Wettbewerbe</Link>
            <a href="/about">Über uns</a>
          </nav>
          <div className="account">
            {session?.user ? (
              <>
                <span className="account-name">{session.user.username}</span>
                <a className="button button-outline" href="/users/logout">Abmelden</a>
              </>
            ) : (
              <a className="button button-outline" href="/users/login">Anmelden</a>
            )}
          </div>
        </div>
      </header>

      <main className="main-content">
        {sessionError && (
          <p className="session-warning" role="alert">
            Der Anmeldestatus konnte nicht geladen werden: {sessionError}
          </p>
        )}
        <Routes>
          <Route path="/" element={<CompetitionsPage session={session} />} />
          <Route
            path="/competitions/:competitionId"
            element={<CompetitionDetailsPage session={session} />}
          />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </main>
      <footer className="site-footer">
        <span>Workingtest Planer</span>
        <span>Wettbewerbe und Ergebnisse im Überblick</span>
      </footer>
    </div>
  );
}
