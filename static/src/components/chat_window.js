/** @odoo-module */
import { Component, onWillStart, useState } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";
import { onMounted, onWillUnmount, useRef } from "@odoo/owl";

export class ChatWindow extends Component {
    setup() {
        this.divRef = useRef("messagesBox");
        this.observer = null;
        onMounted(() => {
            const targetNode = this.divRef.el;

            // إعداد الـ observer
            this.observer = new MutationObserver((mutationsList, observer) => {
                this.scrollToBottom();

            });

            // تهيئة المتابعة
            this.observer.observe(targetNode, {
                childList: true,
                subtree: true,
                characterData: true,
                attributes: true,
            });
        });
        onWillUnmount(() => {
            if (this.observer) {
                this.observer.disconnect();
            }
        });

        this.orm = useService("orm");
        this.messages = useState([]);
        onWillStart(async () => {
            const result = await this.orm.searchRead("chatbot.message", [], ["author", "body", "create_date"]);
            this.messages.push(...result);
        });}

    async scrollToBottom() {
          const box = document.getElementById("scrollBox");
          box.scrollTop = box.scrollHeight;}
    async sendMessage(ev) {
        if (ev.key === "Enter" && ev.target.value.trim()) {
            const body = ev.target.value.trim();
            ev.target.value = "";
            await this.orm.call("chatbot.message", "create_user_message", [body]);
            const result = await this.orm.searchRead("chatbot.message", [], ["author", "body", "create_date"]);
            this.messages.splice(0, this.messages.length, ...result);}
        this.scrollToBottom();}

    static template = "chatbot.ChatWindow";}