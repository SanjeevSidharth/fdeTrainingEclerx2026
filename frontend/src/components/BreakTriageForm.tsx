import { useState, type FormEvent } from 'react';
import type { TradeBreak } from '../api/types';

const EMPTY: TradeBreak = { break_id: '', trade_id: '', counterparty: '', description: '' };

interface Props {
  onSubmit: (brk: TradeBreak) => void | Promise<void>;
  busy?: boolean;
}

export function BreakTriageForm({ onSubmit, busy = false }: Props) {
  const [form, setForm] = useState<TradeBreak>(EMPTY);
  const set = (k: keyof TradeBreak) => (e: { target: { value: string } }) =>
    setForm((f) => ({ ...f, [k]: e.target.value }));

  const handleSubmit = (e: FormEvent) => {
    e.preventDefault();
    void onSubmit(form);
  };

  return (
    <form onSubmit={handleSubmit} aria-label="triage form">
      <label>
        Break ID
        <input value={form.break_id} onChange={set('break_id')} required />
      </label>
      <label>
        Trade ID
        <input value={form.trade_id} onChange={set('trade_id')} required />
      </label>
      <label>
        Counterparty
        <input value={form.counterparty} onChange={set('counterparty')} required />
      </label>
      <label>
        Description
        <textarea rows={4} value={form.description} onChange={set('description')} required />
      </label>
      <button type="submit" disabled={busy}>
        {busy ? 'Triaging…' : 'Triage break'}
      </button>
    </form>
  );
}
