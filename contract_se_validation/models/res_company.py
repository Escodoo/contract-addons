# Copyright 2026 - TODAY, Cristiano Mafra Junior <cristiano.mafra@escodoo.com.br>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    enforce_se_fiscal_lines_consistency = fields.Boolean(
        string="Enforce SE Fiscal Lines Consistency",
        default=True,
        help="If checked, generating a recurring invoice from a contract "
        "whose first line is a SE (Serviço) fiscal document blocks the "
        "generation when other lines diverge from it in fiscal operation "
        "or tax rates.",
    )
