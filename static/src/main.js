/** @odoo-module */
import { registry } from "@web/core/registry";
import { ChatWindow } from "./components/chat_window";

registry.category("actions").add("chatbot.chat_window", ChatWindow);