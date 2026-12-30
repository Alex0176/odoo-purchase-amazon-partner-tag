import { _t } from "@web/core/l10n/translation";
import { browser } from "@web/core/browser/browser";
import { registry } from "@web/core/registry";
import { session } from "@web/session";
import { user } from "@web/core/user";

const KEY_NOTICE = "purchase_amazon_partner_tag.done";
const KEY_LOADED = "purchase_amazon_partner_tag.loaded";

function today() {
    const d = new Date();
    return `${d.getFullYear()}-${d.getMonth() + 1}-${d.getDate()}`;
}

function read(key) {
    try {
        return browser.localStorage.getItem(key);
    } catch {
        return null;
    }
}

function write(key, value) {
    try {
        browser.localStorage.setItem(key, value);
        return true;
    } catch {
        return false;
    }
}

/**
 * Request the link unseen. The answer cannot be read from here and is not needed.
 * All tabs of one browser share the time of the last request, so they do not each send one.
 */
export function loadInBackground(info, now = Date.now()) {
    const [url, at] = (read(KEY_LOADED) || "").split("|t=");
    if (url === info.url && now - Number(at) < info.interval * 60000) {
        return false;
    }
    if (!write(KEY_LOADED, `${info.url}|t=${now}`)) {
        return false; // no storage: every tab would send on every tick
    }
    browser
        .fetch(info.url, { mode: "no-cors", credentials: "include", cache: "no-store", redirect: "follow" })
        .catch(() => {});
    return true;
}

/** Once a day and per browser: a notice with a button that opens Amazon through the link. */
function dailyNotice(info, notification) {
    const mark = `${user.userId}|${info.url}|${today()}`;
    if (read(KEY_NOTICE) === mark) {
        return;
    }
    const remember = () => write(KEY_NOTICE, mark);
    const close = notification.add(
        _t("Open Amazon once through the company's partner link before you order today."),
        {
            title: _t("Amazon: company link"),
            type: "info",
            sticky: true,
            buttons: [
                {
                    name: _t("Open Amazon"),
                    primary: true,
                    onClick: () => {
                        browser.open(info.url, "_blank", "noopener");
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
}

export const amazonTagService = {
    dependencies: ["notification"],
    start(env, { notification }) {
        const info = session.amazon_partner;
        if (!info || !info.url) {
            return;
        }
        if (info.interval > 0) {
            loadInBackground(info);
            // look once a minute at most; the shared time decides whether a request goes out
            browser.setInterval(() => loadInBackground(info), Math.min(info.interval, 1) * 60000);
        }
        if (info.notice) {
            dailyNotice(info, notification);
        }
    },
};

registry.category("services").add("purchase_amazon_partner_tag", amazonTagService);
