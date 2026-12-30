# Copyright 2026 Biricon IT Services GmbH
from odoo.exceptions import ValidationError
from odoo.tests import HttpCase, TransactionCase, new_test_user, tagged


@tagged("post_install", "-at_install")
class TestAmazonTag(TransactionCase):

    def test_info_is_empty_without_a_tag(self):
        self.assertFalse(self.env.company._amazon_partner_info())

    def test_info_carries_tag_and_address_of_the_marketplace(self):
        company = self.env.company
        company.write({"amazon_partner_tag": "firma-21", "amazon_partner_marketplace": "www.amazon.fr"})
        self.assertEqual(company._amazon_partner_info(),
                         {"tag": "firma-21", "url": "https://www.amazon.fr/?tag=firma-21"})

    def test_a_tag_that_would_change_the_address_is_refused(self):
        for bad in ("a b", "x&y=1", "firma-21/..", "-", "ä-21"):
            with self.assertRaises(ValidationError, msg=bad):
                self.env.company.amazon_partner_tag = bad
                self.env.company.flush_recordset()

    def test_settings_write_to_the_company(self):
        settings = self.env["res.config.settings"].create({"amazon_partner_tag": "firma-21"})
        settings.execute()
        self.assertEqual(self.env.company.amazon_partner_tag, "firma-21")
        self.assertEqual(self.env.company.amazon_partner_marketplace, "www.amazon.de")

    def test_every_company_has_its_own_tag(self):
        other = self.env["res.company"].create({"name": "Other Ltd"})
        self.env.company.amazon_partner_tag = "firma-21"
        self.assertFalse(other._amazon_partner_info())


@tagged("post_install", "-at_install")
class TestAmazonTagSession(HttpCase):

    def _session_info(self, login):
        self.authenticate(login, login)
        return self.url_open("/web/session/get_session_info", json={"params": {}}).json()["result"]

    def test_internal_user_gets_the_tag_portal_user_does_not(self):
        self.env.ref("base.main_company").amazon_partner_tag = "firma-21"
        new_test_user(self.env, "tag_intern", groups="base.group_user")
        new_test_user(self.env, "tag_portal", groups="base.group_portal")
        self.assertEqual(self._session_info("tag_intern")["amazon_partner"]["tag"], "firma-21")
        self.assertNotIn("amazon_partner", self._session_info("tag_portal"))
