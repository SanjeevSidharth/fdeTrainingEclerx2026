import { render, screen } from '@testing-library/react';
import { TriageResultCard } from './TriageResultCard';

it('renders confidence as a percentage', () => {
  render(
    <TriageResultCard
      result={{
        break_id: 'B',
        break_type: 'unknown',
        severity: 'high',
        missing_fields: [],
        next_step: 'Escalate',
        confidence: 0.42,
        requires_approval: false,
      }}
    />,
  );
  expect(screen.getByText('42%')).toBeInTheDocument();
  expect(screen.queryByText(/requires analyst approval/i)).not.toBeInTheDocument();
});
