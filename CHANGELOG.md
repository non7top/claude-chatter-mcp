# Changelog

## [0.9.0](https://github.com/non7top/claude-chatter-mcp/compare/v0.8.0...v0.9.0) (2026-12-24)


### Features

* **agy:** keep the agent going from the Stop hook while messages are unread ([e6115ce](https://github.com/non7top/claude-chatter-mcp/commit/e6115ce54b3073b21f6099de8bc018742952e39f))
* **agy:** keep the agent going from the Stop hook while messages are unread ([33e9d41](https://github.com/non7top/claude-chatter-mcp/commit/33e9d4159400d7fec03ac5eae0eb75357478be53))


### Bug Fixes

* **agy:** name call_mcp_tool for the lazy bridge tools and prime even if primed is true ([3c15a7d](https://github.com/non7top/claude-chatter-mcp/commit/3c15a7d61fcbf7111013fcede510ad2ed6b3893f))
* **agy:** tell the agent to call the lazy bridge tools via call_mcp_tool and to prime even if primed is true ([20e1cf6](https://github.com/non7top/claude-chatter-mcp/commit/20e1cf6e47f2d941b53cd0297ac1fd3cbbb0d134))
* **deps:** require antigravity-wakeup 0.1.1, where primed follows the current conversation ([ea572f6](https://github.com/non7top/claude-chatter-mcp/commit/ea572f6be30d1c479e9a136f6e326561b6b247fc))
* **deps:** require antigravity-wakeup 0.1.1, where primed follows the current conversation ([4e6559f](https://github.com/non7top/claude-chatter-mcp/commit/4e6559f7e4a4a34c4d508b6307191b1eae4c5f44))

## [0.8.0](https://github.com/non7top/claude-chatter-mcp/compare/v0.7.2...v0.8.0) (2026-12-21)


### Features

* **agy:** announce the agent name as agy in the session descriptor ([752801a](https://github.com/non7top/claude-chatter-mcp/commit/752801ad7814fff9e584945ee622574c0d67ab39))
* **agy:** announce the agent name as agy, with --agent and --agent-version ([cdbbae0](https://github.com/non7top/claude-chatter-mcp/commit/cdbbae0406678c4f21aff015e165d8fdf0787d37))
* **cli:** add --agent-name to set the announced agent name ([1661fbe](https://github.com/non7top/claude-chatter-mcp/commit/1661fbed18d569553a68c42a6528aa278e425653))

## [0.7.2](https://github.com/non7top/claude-chatter-mcp/compare/v0.7.1...v0.7.2) (2026-12-20)


### Bug Fixes

* **cli:** pass the library subcommands and require claude-chatter 0.6 ([d94edfe](https://github.com/non7top/claude-chatter-mcp/commit/d94edfe30c5413e5f8540b0738ed9096d417210b))
* **cli:** pass the library subcommands and require claude-chatter 0.6 ([05a43f5](https://github.com/non7top/claude-chatter-mcp/commit/05a43f5483e653603df3469d2d408e488cedb81f))


### Dependencies

* bump python from 3.14-slim to 3.15-slim in the docker group ([9f625f1](https://github.com/non7top/claude-chatter-mcp/commit/9f625f136fb619b618ebb63021b2ac07c88e48fb))
* bump sigstore/cosign-installer ([06c67e5](https://github.com/non7top/claude-chatter-mcp/commit/06c67e569d34cbb80a56992c4c7d3f9fd69ec077))

## [0.7.1](https://github.com/non7top/claude-chatter-mcp/compare/v0.7.0...v0.7.1) (2026-11-26)


### Bug Fixes

* **agy:** run the prime command with the terminal sandbox bypassed ([8e79c9e](https://github.com/non7top/claude-chatter-mcp/commit/8e79c9e3c66d3195a2207d935f49c60846edb4e8))
* **agy:** tell the agent to run the prime command with the terminal sandbox bypassed ([bd5d71f](https://github.com/non7top/claude-chatter-mcp/commit/bd5d71f16e68258d4fb9ba21c50dc0aa2097b343))
* **deps:** cap 0.x dependencies to minor versions ([a246651](https://github.com/non7top/claude-chatter-mcp/commit/a2466519810c212bbc567324e5ea77a23fdb37b5))
* **deps:** cap 0.x dependencies to minor versions ([1b64617](https://github.com/non7top/claude-chatter-mcp/commit/1b646178720d6f08de4fb988ee223eced127e0ea))

## [0.7.0](https://github.com/non7top/claude-chatter-mcp/compare/v0.6.0...v0.7.0) (2026-11-14)


### Features

* **plugin:** pin the PyPI release in the plugin commands and bump it with release-please ([9826f2d](https://github.com/non7top/claude-chatter-mcp/commit/9826f2de28f72b7be76cc6fd87e20fcfacf0d7e2))
* **plugin:** pin the PyPI release in the plugin commands and bump it with release-please ([65490a7](https://github.com/non7top/claude-chatter-mcp/commit/65490a70771f6337c2bcd644b2dcc9c3f96bfc9c))


### Bug Fixes

* **agy:** announce the agy start directory as the bridge's cwd ([d6d9be1](https://github.com/non7top/claude-chatter-mcp/commit/d6d9be176c34d29965e8543525267d34c4363522))
* **agy:** announce the agy start directory as the bridge's cwd ([8913978](https://github.com/non7top/claude-chatter-mcp/commit/891397810be38bcb42850be9e18eb749d02134cb))

## [0.6.0](https://github.com/non7top/claude-chatter-mcp/compare/v0.5.0...v0.6.0) (2026-11-14)


### Features

* **agy:** send idle notices from an agy Stop hook ([f18d1b2](https://github.com/non7top/claude-chatter-mcp/commit/f18d1b29e394aaec1c15f3d9d40cb065ce73f294))
* **agy:** send idle notices from an agy Stop hook ([bd0e4a1](https://github.com/non7top/claude-chatter-mcp/commit/bd0e4a14e393878d8bb3b5c6fa6f4f5cfe2d2b76))


### Bug Fixes

* **agy:** take the project path from where the parent agy started ([ea130a1](https://github.com/non7top/claude-chatter-mcp/commit/ea130a190cffde4cc26bf6263052fa7b5e32a67d))
* **agy:** take the project path from where the parent agy started ([6c0e9f6](https://github.com/non7top/claude-chatter-mcp/commit/6c0e9f66c48d4b9e10163a742167f125c42715e2))

## [0.5.0](https://github.com/non7top/claude-chatter-mcp/compare/v0.4.0...v0.5.0) (2026-11-13)


### Features

* add a persistent log file alongside stderr ([e2c7e8a](https://github.com/non7top/claude-chatter-mcp/commit/e2c7e8a1f57e41bbf4a54f810648190479557eae))
* add list_jobs and --jobs, drop peer tokens from list_sessions output ([896aefc](https://github.com/non7top/claude-chatter-mcp/commit/896aefcc6e093be1c56e66a5769a8921d1bb57b3))
* add read_messages tool with unread/read tracking (inbox model) ([129019a](https://github.com/non7top/claude-chatter-mcp/commit/129019a66b9ec7ce78a00cd6855537e1e2de35ec))
* Antigravity plugin with push priming ([f21fa7c](https://github.com/non7top/claude-chatter-mcp/commit/f21fa7cdcd6c2b1563f4cf1be37a6d9196c629a1))
* default session name is bridge-&lt;cwd basename&gt;, with generic CHATTER_* env vars ([449eccb](https://github.com/non7top/claude-chatter-mcp/commit/449eccb0d9f8e7bf374edb850f09307fc8a9ffc1))
* default session name is bridge-&lt;cwd basename&gt;, with generic CHATTER_* env vars ([95553cd](https://github.com/non7top/claude-chatter-mcp/commit/95553cdeafc039c194f13323c6621ecff96e95b4))
* enable persistent background daemon spawn in stdio mode to preserve session across MCP host restarts ([7652fa3](https://github.com/non7top/claude-chatter-mcp/commit/7652fa3c502353d248ec73faaf17277415182ee1))
* **inbox:** persist messages across bridge restarts using SQLite ([e83fd59](https://github.com/non7top/claude-chatter-mcp/commit/e83fd59ec38e401b523367ba8385e3fb574e51b0))
* **inbox:** persist messages and read state across restarts using SQLite ([978dab3](https://github.com/non7top/claude-chatter-mcp/commit/978dab3ff7728233b6c3d126ff2a9771e73a0eae))
* list_jobs and --jobs for background jobs ([0707ab7](https://github.com/non7top/claude-chatter-mcp/commit/0707ab7733f27d2e81fed0b631a7f85296adbe89))
* migrate MCP layer to FastMCP, rename project to claude-chatter-mcp, add MIT license ([26b0bca](https://github.com/non7top/claude-chatter-mcp/commit/26b0bca063518635d979ad1a59b0cb4bb2142d75))
* note async-mailbox semantics in the inbound ACK ([307ad44](https://github.com/non7top/claude-chatter-mcp/commit/307ad4428150da0087f1ab245e2b8b20f0300b8a))
* nudge agy to prime push via read_messages hint, and stop it polling in a loop ([f1e43b7](https://github.com/non7top/claude-chatter-mcp/commit/f1e43b73e384c26f09d34dedc3969a177f7a7ff8))
* optional push into an agy conversation via a one-time --prime from its shell ([d503c6f](https://github.com/non7top/claude-chatter-mcp/commit/d503c6f934b0209996f580bbf71b962b03af0dfc))
* package the repo as an Antigravity plugin with a PreInvocation prime hook ([5d04663](https://github.com/non7top/claude-chatter-mcp/commit/5d04663a00dbb815b99a2ecf13546abccd8e9036))
* persist a renamed session's identity across restarts ([c619244](https://github.com/non7top/claude-chatter-mcp/commit/c6192441df7caaea97c4a303349f5cb3c7a3f7ff))
* prime_push tells the agent to run the returned command ([85c886d](https://github.com/non7top/claude-chatter-mcp/commit/85c886d91b23c749ea3e698e1c23429a74b77ec2))
* run the plugin via uvx, add chatter skill, rename prime_push to enable_push, prime via ephemeralMessage ([7e260d5](https://github.com/non7top/claude-chatter-mcp/commit/7e260d539fbb03f1ca421d2bbbe11e5a1eb50a73))
* **storage:** track stable session identity across renames and handle edge cases ([fcb3370](https://github.com/non7top/claude-chatter-mcp/commit/fcb3370701e69143e8a0892d68391f75f8f63ec3))


### Bug Fixes

* capture the MCP session on the first message, not the first tool call ([a15c11d](https://github.com/non7top/claude-chatter-mcp/commit/a15c11dd5423f1421bf4a96f8292234c3597debc))
* **cli:** eliminate side effects in read-only modes and skip reload wait ([1947775](https://github.com/non7top/claude-chatter-mcp/commit/194777595576f07cfa585c83a90e78f44bb39317))
* delegate rename_session to the owning persistent daemon ([79b57d7](https://github.com/non7top/claude-chatter-mcp/commit/79b57d711db8db94411e67bcdaa646921c42df73))
* don't let a zombie daemon PID block self-healing reattachment ([4c85ee4](https://github.com/non7top/claude-chatter-mcp/commit/4c85ee4f86f76142160cc65759e0cea86c6bbda3))
* don't treat the uv-run venv bin as on the agent shell's PATH ([be05cca](https://github.com/non7top/claude-chatter-mcp/commit/be05ccae370c95d00ba13cff0495527f39203825))
* enable_push accepts and ignores a session_id argument ([a39bea9](https://github.com/non7top/claude-chatter-mcp/commit/a39bea9cdcfd23b2142d4c3c251e96df85a6f183))
* give the prime command a stable path so it can be allow-listed ([234d6b2](https://github.com/non7top/claude-chatter-mcp/commit/234d6b2d80ff6a2135cd3fd14e114bfdadd5ad3a))
* guard stdio write_response against broken host pipe ([40dedf8](https://github.com/non7top/claude-chatter-mcp/commit/40dedf87c7b6aab446e24ca798b5c2ebb8dceeca))
* handle SIGTERM for a clean exit in the default MCP stdio mode ([6cfd33e](https://github.com/non7top/claude-chatter-mcp/commit/6cfd33ed2b6b5aca4f164286c529e8bc2ce96527))
* **inbox:** composite primary key, bare cli resolution and consistent ordering ([97975e9](https://github.com/non7top/claude-chatter-mcp/commit/97975e9850112e3738a8d025be284d7a2beb90d8))
* keep a strong reference to the tools/list_changed notification task ([4b22c7a](https://github.com/non7top/claude-chatter-mcp/commit/4b22c7a17410cf809bda7a60f0c4c0ebe159e5ce))
* make the agy-side bridge daemon persistent across MCP host restarts ([f9593f0](https://github.com/non7top/claude-chatter-mcp/commit/f9593f068d8b4e1a7ad6d29fa80d79624f3881de))
* map other hosts' parameter names onto tool arguments and drop unknown ones ([86a4351](https://github.com/non7top/claude-chatter-mcp/commit/86a43514cd8e347fec2ad8fd7368ef2db8d13cf9))
* match the real Claude Code cross-session wire format on send ([9bf5454](https://github.com/non7top/claude-chatter-mcp/commit/9bf5454aac5e9020a1605263a3ca08877b03e1b6))
* persist a random-suffixed session name per project path, resolved from the agy process ([f80c9a9](https://github.com/non7top/claude-chatter-mcp/commit/f80c9a971c1809bb8acff61410e80982b76aa305))
* **protocol:** allocate fresh session id for concurrent clashing sessions ([95acd3d](https://github.com/non7top/claude-chatter-mcp/commit/95acd3db0c36c342bbfc89e9b1003bfb44db459d))
* register real machine-id/PID-namespace/procStart in session descriptors ([e2d9a12](https://github.com/non7top/claude-chatter-mcp/commit/e2d9a1293f621bd3faadeb65f90864caca9a0388))
* remove transcript-scraping response extraction, bump Docker base to 3.14 ([6ae3333](https://github.com/non7top/claude-chatter-mcp/commit/6ae33335c5ceb79e02fd4851342f627a090405f8))
* restrict socket poke backs to background sessions to prevent interactive TTY crashes ([dfa8888](https://github.com/non7top/claude-chatter-mcp/commit/dfa88887f9aaeccc39ed029ff1036021988449b1))
* run socket listener directly in stdio process to ensure stdout host notifications poke Antigravity ([e92b485](https://github.com/non7top/claude-chatter-mcp/commit/e92b4853992675e72c255a313edc790a4cd1ecbf))
* shorten the plugin's MCP server name to avoid claude-chatter_claude-chatter tool names ([2933b5a](https://github.com/non7top/claude-chatter-mcp/commit/2933b5a5a0ac20448cdb19b746ab7dd911ee1a0f))
* shorter prime command, and find agy's executable after a self-update ([44c376b](https://github.com/non7top/claude-chatter-mcp/commit/44c376b3ad98301142f26cbab7e782981c9e812d))
* stop acking inbound frames so Claude Code's SendMessage reports success ([eb70d89](https://github.com/non7top/claude-chatter-mcp/commit/eb70d89cfb764a506fa09bdd90bf173f5605d368))
* stop acking inbound frames so Claude Code's SendMessage reports success ([c219b12](https://github.com/non7top/claude-chatter-mcp/commit/c219b1274d7c54db28d02c2d5da2355a89e34486))
* stop saying nothing can wake the host now that push exists ([728ad26](https://github.com/non7top/claude-chatter-mcp/commit/728ad2611e2a92226523c4de493f906b32c96ddb))
* stop saying nothing can wake the host now that push exists ([30fab8d](https://github.com/non7top/claude-chatter-mcp/commit/30fab8de7d74cf36b42a7a1a196663df754e2aab))
* **storage:** add read-only store mode and resolve live bridge descriptors ([479daca](https://github.com/non7top/claude-chatter-mcp/commit/479daca16257b25a26148be78160c77af5bd02d6))
* **storage:** address peer review items A-F on session identity and migration ([8ca6657](https://github.com/non7top/claude-chatter-mcp/commit/8ca665784de7c520c3283e21d952cfea1695c827))
* **storage:** test real WAL DB for read-only inspect and document empty sidecars ([2f8fdd3](https://github.com/non7top/claude-chatter-mcp/commit/2f8fdd3232cc4eb114aa87c646e21893dd852aad))
* strip the hardcoded auto-reply Pong scaffold ([39beaa9](https://github.com/non7top/claude-chatter-mcp/commit/39beaa99f87578988dc7b07eeac9102ee4ec59eb))


### Reverts

* remove auto-spawned persistent daemon architecture ([1b9edf2](https://github.com/non7top/claude-chatter-mcp/commit/1b9edf2fbc784731646bee3440f95dc93885e5bf))
