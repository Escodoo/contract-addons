# Copyright 2026 - TODAY, Cristiano Mafra Junior <cristiano.mafra@escodoo.com.br>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.exceptions import UserError
from odoo.tests import TransactionCase
from odoo.tests.common import Form, tagged


@tagged("post_install", "-at_install")
class TestContractSeValidation(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env = cls.env(context=dict(cls.env.context, tracking_disable=True))
        cls.company = cls.env.company
        cls.partner = cls.env.ref("l10n_br_base.res_partner_kmee")
        cls.product = cls.env.ref("l10n_br_fiscal.customized_development_sale")
        cls.fiscal_operation = cls.env.ref("l10n_br_fiscal.fo_venda")
        cls.se_operation_line = cls.env.ref("l10n_br_fiscal.fo_venda_servico")
        cls.other_operation_line = cls.env.ref("l10n_br_fiscal.fo_venda_venda")
        cls.irpj_wh_tax = cls.env["l10n_br_fiscal.tax"].search(
            [("tax_domain", "=", "irpj_wh")], limit=1
        )

    def _create_contract(self, operation_lines_and_taxes):
        contract_form = Form(self.env["contract.contract"])
        contract_form.name = "Test Contract SE Validation"
        contract_form.line_recurrence = True
        contract_form.partner_id = self.partner

        contract = contract_form.save()

        with Form(contract) as contract_edit:
            for operation_line, irpj_wh_tax in operation_lines_and_taxes:
                with contract_edit.contract_line_ids.new() as line:
                    line.product_id = self.product
                    line.fiscal_operation_id = self.fiscal_operation
                    line.fiscal_operation_line_id = operation_line
                    if irpj_wh_tax:
                        line.irpj_wh_tax_id = irpj_wh_tax

        return contract

    def test_se_lines_consistent_do_not_block_invoicing(self):
        contract = self._create_contract(
            [
                (self.se_operation_line, self.irpj_wh_tax),
                (self.se_operation_line, self.irpj_wh_tax),
            ]
        )
        contract.recurring_create_invoice()

    def test_se_lines_mismatch_blocks_invoicing(self):
        contract = self._create_contract(
            [
                (self.se_operation_line, self.irpj_wh_tax),
                (self.se_operation_line, False),
            ]
        )
        with self.assertRaises(UserError):
            contract.recurring_create_invoice()

    def test_non_se_lines_mismatch_is_not_validated(self):
        contract = self._create_contract(
            [
                (self.other_operation_line, self.irpj_wh_tax),
                (self.other_operation_line, False),
            ]
        )
        contract.recurring_create_invoice()

    def test_se_lines_mismatch_is_not_validated_when_disabled_on_company(self):
        self.company.enforce_se_fiscal_lines_consistency = False
        contract = self._create_contract(
            [
                (self.se_operation_line, self.irpj_wh_tax),
                (self.se_operation_line, False),
            ]
        )
        contract.recurring_create_invoice()
