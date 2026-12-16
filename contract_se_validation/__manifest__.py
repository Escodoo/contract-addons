# Copyright 2026 - TODAY, Cristiano Mafra Junior <cristiano.mafra@escodoo.com.br>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

{
    "name": "Contract SE Validation",
    "summary": """
        Validate fiscal operation and tax consistency across contract
        lines for SE (Service) fiscal documents""",
    "version": "16.0.1.0.0",
    "license": "AGPL-3",
    "author": "Odoo Community Association (OCA), Escodoo",
    "website": "https://www.escodoo.com.br",
    "depends": [
        "l10n_br_contract",
    ],
    "data": [
        "views/res_company_views.xml",
        "views/contract_views.xml",
    ],
    "maintainers": ["CristianoMafraJunior"],
    "application": False,
}
