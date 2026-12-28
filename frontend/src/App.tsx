import { useState } from 'react';
import { api } from './api/client';
import type { TradeBreak, TriageResult } from './api/types';
import { BreakTriageForm } from './components/BreakTriageForm';
import { HealthBadge } from './components/HealthBadge';
import { TriageResultCard } from './components/TriageResultCard';

export default function App() {
  const [result, setResult] = useState<TriageResult | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const handleTriage = async (brk: TradeBreak) => {
    setBusy(true);
    setError(null);
    try {
      setResult(await api.triage(brk));
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e));
    } finally {
      setBusy(false);
    }
  };

  return (
    <main>
      <header>
        <h1>Settlement Desk Copilot</h1>
        <HealthBadge />
      </header>
      <BreakTriageForm onSubmit={handleTriage} busy={busy} />
      {error && (
        <p role="alert" className="error">
          {error}
        </p>
      )}
      {result && <TriageResultCard result={result} />}
    </main>
  );
}
