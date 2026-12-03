import { spawn } from "node:child_process";
import { existsSync } from "node:fs";
import { homedir } from "node:os";
import { join } from "node:path";
import type { ExtensionAPI, ExtensionContext } from "@earendil-works/pi-coding-agent";

// Pi has no command hooks, so this extension sends its events to `ayvbrg-hook <event> --harness pi`, the command the other runners call.
const installed = join(homedir(), ".local/bin/ayvbrg-hook");
const bin = process.env.AYVBRG_HOOK || (existsSync(installed) ? installed : "ayvbrg-hook");

type Reply = { deny?: string | null; context?: string | null };

function hook(event: string, payload: Record<string, unknown>): Promise<Reply> {
	return new Promise((resolve) => {
		const child = spawn(bin, [event, "--harness", "pi"], { stdio: ["pipe", "pipe", "ignore"], timeout: 120000 });
		let out = "";
		child.stdout.on("data", (chunk) => (out += chunk));
		child.stdin.on("error", () => {});
		child.on("error", () => resolve({}));
		child.on("close", () => {
			try {
				resolve(out.trim() ? JSON.parse(out) : {});
			} catch {
				resolve({});
			}
		});
		child.stdin.end(JSON.stringify(payload));
	});
}

function text(message: any): string {
	const content = message?.content;
	if (typeof content === "string") return content;
	return Array.isArray(content) ? content.filter((b: any) => b?.type === "text").map((b: any) => b.text).join("\n") : "";
}

export default function (pi: ExtensionAPI) {
	let request = "";
	let continued = false;
	const base = (ctx: ExtensionContext) => ({ cwd: ctx.cwd, session_id: ctx.sessionManager.getSessionId() });
	const note = (content: string, deliverAs: "steer" | "nextTurn") =>
		pi.sendMessage({ customType: "ayvbrg-hook", content, display: false }, { deliverAs });

	pi.on("session_start", async (event, ctx) => {
		const source = event.reason === "resume" || event.reason === "fork" ? "resume" : "startup";
		const reply = await hook("session-start", { ...base(ctx), source });
		if (reply.context) note(reply.context, "nextTurn");
	});

	pi.on("session_compact", async (_event, ctx) => {
		const reply = await hook("session-start", { ...base(ctx), source: "compact" });
		if (reply.context) note(reply.context, "steer");
	});

	pi.on("before_agent_start", async (event, ctx) => {
		if (event.messageType !== "user") return;
		request = event.prompt ?? "";
		continued = false;
		const reply = await hook("prompt", { ...base(ctx), prompt: request });
		if (reply.context) return { message: { customType: "ayvbrg-hook", content: reply.context, display: false } };
	});

	pi.on("tool_call", async (event, ctx) => {
		const reply = await hook("guard", { ...base(ctx), tool_name: event.toolName, tool_input: event.input });
		if (reply.deny) return { block: true, reason: reply.deny };
		if (reply.context) note(reply.context, "steer");
	});

	pi.on("tool_result", async (event, ctx) => {
		if (event.isError || (event.toolName !== "edit" && event.toolName !== "write")) return;
		const reply = await hook("style", { ...base(ctx), tool_name: event.toolName, tool_input: event.input });
		if (reply.context) note(reply.context, "steer");
	});

	pi.on("turn_end", async (event, ctx) => {
		if (!event.toolResults.length) return;
		const reply = await hook("air", { ...base(ctx), request, reply: text(event.message) });
		if (reply.context) note(reply.context, "steer");
	});

	pi.on("agent_end", async (event, ctx) => {
		const last = [...event.messages].reverse().find((m: any) => m.role === "assistant");
		const reply = await hook("stop", { ...base(ctx), reply: text(last), stop_hook_active: continued });
		if (reply.context) note(reply.context, "nextTurn");
		if (reply.deny) {
			continued = true;
			pi.sendMessage({ customType: "ayvbrg-hook", content: reply.deny, display: false }, { deliverAs: "followUp", triggerTurn: true });
		}
	});
}
