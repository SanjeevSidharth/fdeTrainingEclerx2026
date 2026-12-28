import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import App from './App';
import type { TriageResult } from './api/types';

const triage: TriageResult = {
  break_id: 'BRK-1',
  break_type: 'ssi_mismatch',
  severity: 'medium',
  missing_fields: [],
  next_step: 'Compare SSI',
  confidence: 0.8,
  requires_approval: true,
};

function mockFetch(handler: (url: string) => Response) {
  vi.stubGlobal(
    'fetch',
    vi.fn((url: string) => Promise.resolve(handler(url))),
  );
}

const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json' } });

async function fillAndSubmit() {
  const user = userEvent.setup();
  await user.type(screen.getByLabelText('Break ID'), 'BRK-1');
  await user.type(screen.getByLabelText('Trade ID'), 'TRD-1');
  await user.type(screen.getByLabelText('Counterparty'), 'Acme');
  await user.type(screen.getByLabelText('Description'), 'SSI mismatch');
  await user.click(screen.getByRole('button', { name: /triage break/i }));
}

describe('App', () => {
  beforeEach(() => vi.unstubAllGlobals());

  it('shows backend health', async () => {
    mockFetch(() => json({ status: 'ok', version: '0.1.0' }));
    render(<App />);
    expect(await screen.findByText('Backend: ok')).toBeInTheDocument();
  });

  it('submits a break and renders the triage result', async () => {
    mockFetch((url) => (url.endsWith('/triage') ? json(triage) : json({ status: 'ok' })));
    render(<App />);
    await fillAndSubmit();
    expect(await screen.findByLabelText('triage result')).toHaveTextContent('ssi_mismatch');
    expect(screen.getByText(/requires analyst approval/i)).toBeInTheDocument();
  });

  it('shows an error when triage fails', async () => {
    mockFetch((url) => (url.endsWith('/triage') ? json({}, 500) : json({ status: 'ok' })));
    render(<App />);
    await fillAndSubmit();
    expect(await screen.findByRole('alert')).toHaveTextContent('500');
  });
});
