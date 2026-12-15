# Copyright 2026 - TODAY, Cristiano Mafra Junior <cristiano.mafra@escodoo.com.br>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import _, models
from odoo.exceptions import UserError

SE_DOCUMENT_TYPE_CODE = "SE"

FISCAL_CONSISTENCY_FIELDS = [
    ("fiscal_operation_id", "Operação Fiscal"),
    ("fiscal_operation_line_id", "Linha de Operação Fiscal"),
    ("icms_tax_id", "ICMS"),
    ("issqn_tax_id", "ISSQN"),
    ("icmsst_tax_id", "ICMS ST"),
    ("icmsfcpst_tax_id", "FCP ST"),
    ("pisst_tax_id", "PIS ST"),
    ("cofinsst_tax_id", "COFINS ST"),
    ("pis_tax_id", "PIS"),
    ("cofins_tax_id", "COFINS"),
    ("csll_tax_id", "CSLL"),
    ("irpj_tax_id", "IRPJ"),
    ("inss_tax_id", "INSS"),
    ("issqn_wh_tax_id", "ISSQN Retido"),
    ("pis_wh_tax_id", "PIS Retido"),
    ("cofins_wh_tax_id", "COFINS Retido"),
    ("csll_wh_tax_id", "CSLL Retido"),
    ("irpj_wh_tax_id", "IRPJ Retido"),
    ("inss_wh_tax_id", "INSS Retido"),
]


class ContractContract(models.Model):
    _inherit = "contract.contract"

    def _recurring_create_invoice(self, date_ref=False):
        self._check_se_fiscal_lines_consistency()
        return super()._recurring_create_invoice(date_ref=date_ref)

    def _check_se_fiscal_lines_consistency(self):
        existing_fields = self.env["contract.line"].fields_get(
            [field for field, _label in FISCAL_CONSISTENCY_FIELDS]
        )
        for contract in self:
            if not contract.company_id.enforce_se_fiscal_lines_consistency:
                continue

            lines = contract.contract_line_ids
            if len(lines) < 2:
                continue

            reference_line = lines[0]
            if (
                reference_line.fiscal_operation_line_id.document_type_id.code
                != SE_DOCUMENT_TYPE_CODE
            ):
                continue

            mismatches = []
            for position, line in enumerate(lines[1:], start=2):
                for field, label in FISCAL_CONSISTENCY_FIELDS:
                    if field not in existing_fields:
                        continue
                    if line[field] != reference_line[field]:
                        mismatches.append(
                            _(
                                "Line %(position)s (%(product)s) - %(label)s: "
                                "%(value)s | 1st line: %(reference_value)s",
                                position=position,
                                product=line.product_id.display_name or line.name or "",
                                label=label,
                                value=line[field].display_name or _("(empty)"),
                                reference_value=reference_line[field].display_name
                                or _("(empty)"),
                            )
                        )

            if mismatches:
                raise UserError(
                    _(
                        "Contract %(contract)s (SE document): all lines must "
                        "have the same fiscal operation and the same tax "
                        "rates as the 1st line.\n\nMismatches:\n- %(mismatches)s",
                        contract=contract.name,
                        mismatches="\n- ".join(mismatches),
                    )
                )
