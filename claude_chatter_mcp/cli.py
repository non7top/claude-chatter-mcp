"""
CLI entry point. Handles the MCP server (default mode) and the Antigravity
prime modes; the plain claude-chatter modes (--list, --send, ...) are handed
to the claude-chatter library's own CLI.
"""
import os
import sys
import json
import asyncio
import logging
import argparse
import importlib.metadata
from logging.handlers import RotatingFileHandler

# mcp_server pulls in fastmcp, which only the default (MCP stdio) mode needs -
# import it lazily so the library modes don't pay that cost.

_LOG_FORMAT = "%(asctime)s [%(levelname)s] [pid=%(process)d] %(message)s"
_log_handlers = [logging.StreamHandler(sys.stderr)]
try:
    # A host-spawned bridge (uvx via Antigravity) has no persistent stderr to
    # read after the fact - a real log file is the difference between "catch
    # it live with strace" and "just read what happened." Shared across all
    # bridge processes/workspaces; pid in the format string disambiguates
    # interleaved lines. Rotated to bound growth on a long-lived daemon.
    _log_dir = os.path.expanduser("~/.claude/logs")
    os.makedirs(_log_dir, exist_ok=True)
    _log_handlers.append(
        RotatingFileHandler(
            os.path.join(_log_dir, "claude-chatter.log"),
            maxBytes=5 * 1024 * 1024,
            backupCount=3
        )
    )
except OSError:
    pass  # fall back to stderr-only rather than fail the whole process over logging

logging.basicConfig(level=logging.INFO, format=_LOG_FORMAT, handlers=_log_handlers)
logger = logging.getLogger("SocketBridgeMCP")

# The library only knows the CHATTER_* names; the AGY_* ones are this
# package's older spellings and are still honored.
_AGY_ENV_ALIASES = {
    "AGY_SESSION_NAME": "CHATTER_SESSION_NAME",
    "AGY_MCP_BRIDGE_SOCKET": "CHATTER_BRIDGE_SOCKET",
}

_LIBRARY_MODES = ("standalone", "list", "jobs", "inbox", "history", "send", "purge")
# The library prints tables by default; these flags have always printed JSON, so keep that.
_JSON_MODES = ("list", "jobs", "inbox", "history", "send")


def _apply_env_aliases():
    for old, new in _AGY_ENV_ALIASES.items():
        if old in os.environ and new not in os.environ:
            os.environ[new] = os.environ[old]


def _announce_agent(agent=None, agent_version=None):
    # The library reads these when it writes the session descriptor (the AGENT column of `chatter list`).
    if agent:
        os.environ["CHATTER_AGENT"] = agent
    if agent_version:
        os.environ["CHATTER_AGENT_VERSION"] = agent_version
    os.environ.setdefault("CHATTER_AGENT", "agy")
    try:
        os.environ.setdefault("CHATTER_AGENT_VERSION", importlib.metadata.version("claude-chatter-mcp"))
    except importlib.metadata.PackageNotFoundError:
        pass


def _library_argv(args, mode):
    argv = []
    for flag, value in (("--socket", args.socket), ("--name", args.name), ("--db", args.db), ("--project-path", args.project_path)):
        if value is not None:
            argv += [flag, value]
    argv.append(mode)
    if mode in _JSON_MODES:
        argv.append("--json")
    if mode == "send":
        argv += args.send
    return argv


def main():
    parser = argparse.ArgumentParser(description="Claude Bridge MCP Server & Standalone CLI Tool")
    parser.add_argument("--socket", type=str, default=None, help="Path to bridge Unix socket")
    parser.add_argument("--name", type=str, default=None, help="Session name announced to Claude Code (default: derived from cwd, stable across restarts)")
    parser.add_argument("--agent", type=str, default=None, help="Agent name announced in the session descriptor and shown in the AGENT column of `chatter list` (default: CHATTER_AGENT, else agy)")
    parser.add_argument("--agent-version", type=str, default=None, help="Version of this tool, announced as <tool version>/<library version> (default: CHATTER_AGENT_VERSION, else the claude-chatter-mcp version)")
    parser.add_argument("--db", type=str, default=None, help="Path to SQLite database for message persistence")
    parser.add_argument("--project-path", type=str, default=None, help="Explicit project directory path (default: CHATTER_PROJECT_PATH, else the directory the parent agy was started in, else the cwd)")

    mode_group = parser.add_argument_group("Execution Modes")
    mode_group.add_argument("--standalone", "--daemon", action="store_true", help="Run as standalone daemon server without stdio MCP loop")
    mode_group.add_argument("--list", action="store_true", help="List all active Claude Code sessions")
    mode_group.add_argument("--jobs", action="store_true", help="List Claude Code background jobs (including finished ones) from ~/.claude/jobs")
    mode_group.add_argument("--inbox", action="store_true", help="List unread inbound messages from persisted inbox")
    mode_group.add_argument("--history", action="store_true", help="List full persisted message history")
    mode_group.add_argument("--send", nargs=2, metavar=("SESSION", "MESSAGE"), help="Send message to target Claude Code session")
    mode_group.add_argument("--prime", action="store_true", help="From an Antigravity shell tool: hand this agy's push endpoint to its bridge so it can wake the session on inbound messages")
    mode_group.add_argument("--prime-hook", action="store_true", help="Antigravity PreInvocation hook: reads hook JSON on stdin and prints the JSON that makes the session prime push (see --prime)")
    mode_group.add_argument("--stop-hook", action="store_true", help="Antigravity Stop hook: reads hook JSON on stdin and tells this agy's bridge the turn ended, so it can send idle notices to sessions that subscribed with notify_when_idle")
    mode_group.add_argument("--purge", action="store_true", help="Proactively scan and purge dead session files")

    args = parser.parse_args()

    if args.stop_hook:
        from .idle import run_stop_hook
        print(run_stop_hook(sys.stdin.read()))
        sys.exit(0)

    if args.prime_hook or args.prime:
        from .agy_glue import make_prime
        prime = make_prime()
        if args.prime_hook:
            print(prime.run_hook(sys.stdin.read()))
            sys.exit(0)
        result = prime.prime_from_shell()
        print(json.dumps(result, indent=2))
        sys.exit(0 if result.get("ok") else 1)

    _apply_env_aliases()
    _announce_agent(args.agent, args.agent_version)

    mode = next((m for m in _LIBRARY_MODES if getattr(args, m)), None)
    if mode:
        from claude_chatter.cli import main as library_main
        library_main(_library_argv(args, mode))
        return

    from .agy_glue import resolve_project_path
    from .mcp_server import run_mcp_server, make_protocol
    project_path = resolve_project_path(args.project_path)
    if project_path and not args.project_path:
        # The announced descriptor's cwd is the process cwd, and agy launches a plugin's server from the plugin dir.
        try:
            os.chdir(project_path)
        except OSError as e:
            logger.warning(f"Could not change to the agy start directory {project_path}: {e}")
    protocol = make_protocol(args.socket, args.name, db_path=args.db, project_path=project_path)
    try:
        asyncio.run(run_mcp_server(protocol))
    except (KeyboardInterrupt, SystemExit):
        logger.info("Shutting down bridge daemon gracefully.")
    except Exception as e:
        logger.error(f"Fatal server error: {e}")
        sys.exit(0)


if __name__ == "__main__":
    main()
