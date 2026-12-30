# purchase_amazon_partner_tag

Odoo 19. Under Settings > Purchase > Amazon the company stores its own Amazon partner tag, or the
whole link of a partner or bonus programme with all its parameters. The module keeps that link on
Amazon in the browsers of all internal users, so that no partner link of somebody else is attached
to company purchases:

- **In the background:** while a user works in the backend, the web client requests the link unseen
  every N minutes (setting, 0 = off). All tabs of one browser share the interval. Whether Amazon
  counts such a request depends on the browser: many browsers send no Amazon cookies with a request
  that comes from another site.
- **Daily notice:** once a day and per browser, a notice with a button that opens Amazon through
  the link in a new tab (setting, on by default). This works in every browser.

Only addresses of the form https://www.amazon.<marketplace>/... are accepted. Every internal user
can see the stored link in their session data. Nothing stored: the module does nothing.
