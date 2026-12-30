# purchase_amazon_partner_tag

Odoo 19. The company stores its own Amazon partner tag under Settings > Purchase > Amazon.
Once a day and per browser, every internal user sees a notice after login, wherever they land in
the backend, with a button that opens Amazon with that tag in a new tab. This replaces a partner
link of somebody else in the browser, so that company purchases do not show up in a third party's
partner reports.

The tag is set by a click, not in the background: Amazon accepts a tag only from a page the user
opened, and browsers block hidden requests of this kind.

No tag stored: the module does nothing.
