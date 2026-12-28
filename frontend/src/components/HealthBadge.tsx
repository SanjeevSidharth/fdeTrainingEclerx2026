import { useEffect, useState } from 'react';
import { api } from '../api/client';

export function HealthBadge() {
  const [status, setStatus] = useState<'checking' | 'ok' | 'down'>('checking');

  useEffect(() => {
    api
      .health()
      .then(() => setStatus('ok'))
      .catch(() => setStatus('down'));
  }, []);

  return <span aria-label="backend status">Backend: {status}</span>;
}
