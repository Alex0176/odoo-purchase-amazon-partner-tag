# Amazon partner link for company purchases (Odoo 19)

`purchase_amazon_partner_tag` lets a company store its own Amazon partner link and keeps it in
the browsers of its staff, so that purchases made for the company are credited where the company
wants them, for example to the account of a bonus programme, and no partner link of somebody
else is attached to them.

Typical use: a bonus programme such as Miles & More gives its members an Amazon link with several
parameters (`tag`, `ascsubtag`, ...) through which purchases are credited to the member's account.
Store that whole link once; every internal user then gets it without looking for it.

## Settings

*Settings > Purchase > Amazon*, per company:

| Setting | Meaning |
|---|---|
| Own Partner Link | A bare partner tag (`mycompany-21`, opens amazon.de) or a whole link `https://www.amazon.<marketplace>/...` with all its parameters. Empty: the module does nothing. |
| Load in the Background Every (Minutes) | While a user works in the backend, the web client requests the link unseen at this interval. All tabs of one browser share the interval. 0 = off, at most 1440. |
| Daily Notice with Button | Once a day and per browser, a notice after login, wherever the user lands, with a button that opens Amazon through the link in a new tab. On by default. |

## What to know before switching it on

- **Read the terms of your programme.** Partner and bonus programmes usually expect the link to be
  opened by the buyer. Whether a request in the background is allowed, and whether purchases for
  your own company are credited at all, is decided by those terms, not by this module.
- **The background request may have no effect.** Many browsers send no Amazon cookies with a
  request that comes from another site, and then Amazon cannot tell whose browser asked. The daily
  notice with its button works in every browser.
- **The link is visible to staff.** Every internal user receives the stored link in their session
  data, including a member number it may contain.
- Only addresses on `www.amazon.` followed by a marketplace are accepted (de, at, fr, it, es, nl,
  pl, se, com.be, co.uk, com), over https, without port or user name.

## Installation

Depends on `purchase` and `web`. Copy the folder `purchase_amazon_partner_tag` into an addons
path, update the apps list, install. German translation included.

## Licence

AGPL-3.0 or later. This module is not affiliated with, endorsed by or sponsored by Amazon or
Miles & More; the names are used only to describe what the module works with.
