import type { TriageResult } from '../api/types';

export function TriageResultCard({ result }: { result: TriageResult }) {
  return (
    <section className="card" aria-label="triage result">
      <h2>Triage: {result.break_id}</h2>
      <dl>
        <dt>Break type</dt>
        <dd>{result.break_type}</dd>
        <dt>Severity</dt>
        <dd>{result.severity}</dd>
        <dt>Confidence</dt>
        <dd>{Math.round(result.confidence * 100)}%</dd>
        <dt>Next step</dt>
        <dd>{result.next_step}</dd>
      </dl>
      {result.requires_approval && <p>⚠ Requires analyst approval before any action.</p>}
    </section>
  );
}
