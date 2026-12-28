// Mirrors backend/src/sdc/domain/models.py — keep in sync.
export type BreakType =
  | 'ssi_mismatch'
  | 'missing_or_wrong_allocation'
  | 'price_or_quantity_mismatch'
  | 'unmatched_confirmation'
  | 'corporate_action_impact'
  | 'insufficient_securities'
  | 'unknown';

export type Severity = 'low' | 'medium' | 'high';

export interface TradeBreak {
  break_id: string;
  trade_id: string;
  counterparty: string;
  description: string;
}

export interface TriageResult {
  break_id: string;
  break_type: BreakType;
  severity: Severity;
  missing_fields: string[];
  next_step: string;
  confidence: number;
  requires_approval: boolean;
}
