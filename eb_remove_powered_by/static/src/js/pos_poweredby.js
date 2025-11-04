/** @odoo-module **/

import { PosOrder } from "@point_of_sale/app/models/pos_order";
import { patch } from "@web/core/utils/patch";

patch(PosOrder.prototype, {
    get poweredByText() {
        if (this.config_id.powered_by_remove) {
            return "";
        } else if (this.config_id.powered_by_replace && this.config_id.powered_by) {
            return this.config_id.powered_by;
        }
        else {
            return "Powered by Odoo"
        }
    },
});
