This module validates, when a contract's recurring invoice is generated,
that all lines of a contract whose fiscal operation line points to a
Brazilian "SE" (Serviço) fiscal document type share the same fiscal
operation, fiscal operation line and tax rates (ICMS, ISSQN,
PIS/COFINS/CSLL/IRPJ/INSS, their ST and withheld variants) as the first
line of the contract.

Only the lines that would actually be invoiced (as determined by
``contract._get_lines_to_invoice()``) are compared — canceled lines and
lines not yet due are ignored.

- When invoicing is triggered manually (the "Create invoices" button, or
  calling ``recurring_create_invoice()`` directly), a mismatch blocks that
  contract with a ``UserError`` listing every field that differs, per line.
- When invoicing is triggered by the scheduled action (cron), a mismatching
  contract is skipped instead of blocking the whole batch: the other
  contracts in the same run are still invoiced, and an activity is
  scheduled on the skipped contract (assigned to its responsible user) so
  it can be fixed.
- The "Validate SE Fiscal Lines" button on the contract form lets anyone
  check (and get the same detailed error for) a contract's fiscal
  consistency at any time, without waiting for an invoicing attempt. If
  the contract is valid, any pending "SE fiscal lines are inconsistent"
  activity on it is marked done.

This validation can be enabled or disabled per company via the
"Enforce SE Fiscal Lines Consistency" checkbox, under
Settings > Companies > *your company* > Fiscal > Contract.
