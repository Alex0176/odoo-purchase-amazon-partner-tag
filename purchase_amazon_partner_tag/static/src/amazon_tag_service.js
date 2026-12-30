import { _t } from "@web/core/l10n/translation";
import { registry } from "@web/core/registry";
import { session } from "@web/session";
import { user } from "@web/core/user";

const KEY = "purchase_amazon_partner_tag.done";

function today() {
    const d = new Date();
    return `${d.getFullYear()}-${d.getMonth() + 1}-${d.getDate()}`;
}

/**
 * Once a day and per browser: offer to open Amazon with the company's own partner tag.
 * Amazon accepts a tag only from a page the user opened, so this is one click and not
 * a request in the background.
 */
export const amazonTagService = {
    dependencies: ["notification"],
    start(env, { notification }) {
        const info = session.amazon_partner;
        if (!info || !info.tag || !info.url) {
            return;
        }
        const mark = `${user.userId}|${info.tag}|${today()}`;
        let done;
        try {
            done = window.localStorage.getItem(KEY) === mark;
        } catch {
            return; // no storage, no way to keep it to once a day
        }
        if (done) {
            return;
        }
        const remember = () => {
            try {
                window.localStorage.setItem(KEY, mark);
            } catch {
                // asked again on the next page load
            }
        };
        const close = notification.add(
            _t("Open Amazon once with the company's partner tag before you order today."),
            {
                title: _t("Amazon: company tag"),
                type: "info",
                sticky: true,
                buttons: [
                    {
                        name: _t("Open Amazon"),
                        primary: true,
                        onClick: () => {
                            window.open(info.url, "_blank", "noopener");
                            remember();
                            close();
                        },
                    },
                    {
                        name: _t("Not today"),
                        onClick: () => {
                            remember();
                            close();
                        },
                    },
                ],
            }
        );
    },
};

registry.category("services").add("purchase_amazon_partner_tag", amazonTagService);
