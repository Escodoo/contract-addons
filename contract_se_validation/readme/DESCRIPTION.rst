This module validates, when a contract's recurring invoice is generated,
that all lines of a contract whose fiscal operation line points to a
Brazilian "SE" (Serviço) fiscal document type share the same fiscal
operation, fiscal operation line and tax rates (ICMS, ISSQN,
PIS/COFINS/CSLL/IRPJ/INSS, their ST and withheld variants) as the first
line of the contract.

If any line diverges from the first line, invoice generation is blocked
with a ``UserError`` listing every field that differs, per line.

This validation can be enabled or disabled per company via the
"Enforce SE Fiscal Lines Consistency" checkbox, under
Settings > Companies > *your company* > Fiscal > Contract.
