/** @odoo-module **/

import { CustomerDisplay } from "@point_of_sale/customer_display/customer_display";
import { patch } from "@web/core/utils/patch";

patch(CustomerDisplay.prototype, {
    get poweredByText() {
        const session = this.session || {};

        const poweredByRemove = session.powered_by_remove === "True" || session.powered_by_remove === true;
        const poweredByReplace = session.powered_by_replace === "True" || session.powered_by_replace === true;
        const poweredBy = session.powered_by;

        if (poweredByRemove) {
            return "";
        } else if (poweredByReplace && poweredBy) {
            return poweredBy;
        } else {
            return "Powered by Odoo";
        }
    },
});
