# Copyright 2026 Biricon IT Services GmbH
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo.exceptions import ValidationError
from odoo.tests import HttpCase, TransactionCase, new_test_user, tagged

LINK = "https://www.amazon.de/b?ascsubtag=1234567890&node=27010405031&tag=programme-21"


@tagged("post_install", "-at_install")
class TestAmazonLink(TransactionCase):

    def test_info_is_empty_without_a_link(self):
        self.assertFalse(self.env.company._amazon_partner_info())

    def test_a_bare_tag_opens_the_german_marketplace(self):
        self.env.company.amazon_partner_link = " firma-21 "
        self.assertEqual(self.env.company._amazon_partner_info(),
                         {"url": "https://www.amazon.de/?tag=firma-21", "interval": 0, "notice": True})

    def test_a_whole_link_is_kept_with_all_parameters(self):
        self.env.company.amazon_partner_link = LINK
        self.assertEqual(self.env.company._amazon_partner_info()["url"], LINK)

    def test_only_amazon_addresses_are_accepted(self):
        for bad in ("a b", "x&y=1", "http://www.amazon.de/?tag=a-21", "https://www.amazon.de.evil.example/?tag=a-21",
                    "https://evil.example/?u=www.amazon.de", "https://user@www.amazon.de/", "https://www.amazon.de:8443/",
                    "javascript:alert(1)", "https://www.amazon.de/ ?tag=a", "//www.amazon.de/"):
            with self.assertRaises(ValidationError, msg=bad):
                self.env.company.amazon_partner_link = bad
                self.env.company.flush_recordset()

    def test_settings_write_to_the_company(self):
        self.env["res.config.settings"].create({
            "amazon_partner_link": LINK, "amazon_partner_interval": 30, "amazon_partner_notice": False}).execute()
        self.assertEqual(self.env.company._amazon_partner_info(), {"url": LINK, "interval": 30, "notice": False})

    def test_the_interval_stays_within_a_day(self):
        from psycopg2.errors import CheckViolation
        from odoo.tools import mute_logger
        for bad in (-1, 1441):
            with self.assertRaises(CheckViolation), mute_logger("odoo.sql_db"), self.env.cr.savepoint():
                self.env.company.amazon_partner_interval = bad
                self.env.company.flush_recordset()

    def test_saving_another_setting_stores_no_link(self):
        settings = self.env["res.config.settings"].create({})
        self.assertFalse(settings.amazon_partner_link)
        self.assertEqual(settings.amazon_partner_interval, 0)
        settings.execute()
        self.assertFalse(self.env.company.amazon_partner_link)
        self.assertFalse(self.env.company._amazon_partner_info())

    def test_every_company_has_its_own_link(self):
        other = self.env["res.company"].create({"name": "Other Ltd"})
        self.env.company.amazon_partner_link = "firma-21"
        self.assertFalse(other._amazon_partner_info())


@tagged("post_install", "-at_install")
class TestAmazonLinkSession(HttpCase):

    def _session_info(self, login):
        self.authenticate(login, login)
        return self.url_open("/web/session/get_session_info", json={"params": {}}).json()["result"]

    def test_internal_user_gets_the_link_portal_user_does_not(self):
        self.env.ref("base.main_company").amazon_partner_link = LINK
        new_test_user(self.env, "tag_intern", groups="base.group_user")
        new_test_user(self.env, "tag_portal", groups="base.group_portal")
        self.assertEqual(self._session_info("tag_intern")["amazon_partner"],
                         {"url": LINK, "interval": 0, "notice": True})
        self.assertNotIn("amazon_partner", self._session_info("tag_portal"))
