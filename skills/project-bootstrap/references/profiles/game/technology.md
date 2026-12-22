# Game technology

How a game's engine, tools and services are chosen. §1, §2, §4 and §5 hold rules that last. §3 is a
dated table of starting candidates, and the only place in the game profile that names a product.

## 1. Rules that last

- **The rules live in a core** with no graphics, no clock and chance only from a seed, so that an
  agent tests them in seconds. This matters more than the choice of engine. An option that makes it
  impossible is out.
- **Name the capability first, then the product.** §2 lists the capabilities. Decide which ones this
  game needs, then look for a tool for each.
- **Score every option on the same seven points,** each met, partly met or not met:
  1. text files an agent can read, write and compare;
  2. running, testing and exporting from a command line, without a screen;
  3. a tool server or documentation made for agents;
  4. export to every platform the game names;
  5. licence, price and the territories and ages it excludes;
  6. maturity: a stable release, and one in the last twelve months (guess);
  7. a fallback: what replaces it, and what that would cost.
- **"It compiles" is never evidence** for a feature a player sees. A run, a clip or a screenshot is.
- **Only code and data can be built by many agents at once.** Scenes made in an editor, generated
  assets and the feel of the game are built one after another. Prefer the option that keeps more of
  the game in code and data.
- **A person opens every account, accepts every licence or terms, signs in for the first time and
  pays.** An agent never does. It says which tool needs it, what it costs and what the terms limit,
  then waits.

## 2. Capabilities

Accept a tool when it meets its row here and its score on §1 is in the comparison of §4. The proof is
then part of the first feature that uses the tool, run in this project on the game's own example. A
maker's demonstration is not proof.

| Capability | Needed when | Accept a tool when | What proves it works |
|---|---|---|---|
| engine | Always. For cards, boards and text, the platform's own interface toolkit can be the engine. | Scenes and settings are text or made by a script, and one command exports to each platform of the game. | The example starts, takes one input and closes, in an exported build on the weakest target device. |
| server | Two devices share a result: always from `online` up. | It runs the rules core without a screen and decides every outcome. The players one process holds, and its monthly cost, are known. | Two clients play the example against it. It refuses a false message, and lets a client that dropped come back. |
| concept art | Nobody supplies the pictures that set the art direction. | The output may be used in a game that is sold, and reference pictures can be given as input. | A sheet of several subjects in one style, which the owner approves. |
| mesh | The game is 3D and its models are neither supplied nor built from simple shapes. | The output may be sold inside a game. The engine imports the format, and the size can be held to the asset class's budget. | One model passes its asset class's acceptance test inside the engine. |
| rig | A body has to move and its model has no skeleton. | It covers the body's plan (two legs, four legs, wings), and its skeleton fits the source of motion. | The rigged model plays a clip in the engine and no joint tears or collapses. |
| motion | Bodies move in ways that code alone does not make. | It has the clips on the game's list, for that skeleton, and may be used everywhere the game is sold. | Standing, moving and one action play and blend in the engine, in a recorded clip. |
| sound | The look-and-sound document lists events that make a sound. | The output may ship inside a game that is sold, in a format and length the events need. | A recording of the core loop in which each of its events is heard. |
| music | The look-and-sound document asks for music. | Its terms allow a game at the income the owner expects. | A track plays in the game and repeats with no gap or click that can be heard. |
| voice | Lines are spoken. | The voice may be used in a game that is sold, no living person is imitated without written consent, and every planned language is covered. | Two lines for each character, heard in the game and approved by the owner. |
| maps | Levels or land are too large to write by hand as plain data. | The source is text or made by a script, and one command turns it into what the engine loads. | The example's map is built by that command and loads, and every exit can be reached. |
| strings | The game shows text, from `small` up, with one language too. | There is one text file per language, with plurals and placeholders, and a check runs from a command line. | A build in a false, longer language shows no cut text and no text outside the files. |
| unit test | The rules core exists. | One command runs once, needs no screen, writes a report a program can read and fails with an error code. | The worked examples of the core rules are tests, and breaking one rule on purpose makes the run fail. |
| play driver | From `small` up, from the first milestone after the prototype that builds something playable. | It starts the real build, or runs the project while a separate check starts each exported build. It sends real input, reads the game's state and reports a failure as an error code. | It plays the example from start to win and from start to loss. |
| visual check | A screen has been approved and must not change by accident. | It compares pictures from the real build, its tolerance is a setting, and a script can fail on it. | Two runs without a change pass, and moving one object on purpose fails. |
| simulator | Balance, odds or an economy are settled by numbers. | It runs the real rules core, never a second model of it, and takes a seed. | The same seed gives the same result twice, and a worked example gives its written result. |
| load bots | From `online` up, before the first public test. | It speaks the game's real protocol, runs on another machine than the server, and writes errors and delays to a file. | The planned number of players stays within the allowed delay, and a server made too small fails the run. |
| crash reports | People outside the team play a build after the prototype. | It catches script errors and engine crashes on every platform of the game, and the owner accepts what it stores about players. | A crash caused on purpose in an exported build arrives with readable names of functions. |
| telemetry | A success criterion needs numbers from play: always from `online` up. | An agent can read the answers back, players can refuse, and one player's data can be deleted. | One session of an exported build sends the listed events, and a query answers one of their questions. |
| purchases | A player pays for something, the game itself included when it is unlocked from inside. | Every store the game names allows it, and its fee, its refund rules and what it asks of the seller are known. | In the store's test mode a purchase unlocks what was bought, a cancelled one does not, and a new installation gets it back. |
| hosting | The game runs on a server or is opened from a web address. | One command puts a build there, the cost per month at the expected number of players is known, and spending has a limit. | A build put there by that command is played from another network, and the build before it can be put back. |
| CI | From `small` up. | Its steps are text in the repository, it can build for every platform of the game, and its cost fits the CI budget. | A change with a broken test fails, and the same change repaired passes. |
| release | A build goes to anyone outside the team. | A script uploads it, an earlier build can be put back, and the steps only a person can do are listed. | A build uploaded to a closed channel installs and starts on a device that never had the game. |

## 3. Starting candidates, with their dates

Look a capability up by its §2 name in the first column; engines and servers are also split by kind
of game. A row is a place to start the check of §4, not a review: its pages were read on the day in
the last column, and nothing was installed or compared in use. A row older than 60 days is a lead to
check, not an answer. "Press" marks a fact that does not come from the maker. *Source* is a page that
supports the row's facts, and another page that sets a limit is linked beside it; which candidate
comes first is a judgement. A tool named under *Leave it when* has limits of its own: a row gives
those found, and the check of §4 reads its terms before it is used.

| For | Candidate | Leave it when | Licence and limits | Source | Checked |
|---|---|---|---|---|---|
| engine: puzzle and card games | TypeScript 7.1 and the page's own elements, with no engine. Cards, boards and menus are page elements, and everything is text. | Many sprites or effects move: see 2D browser. A phone store comes first: see store-first mobile. | Free (Apache-2.0). To reach the stores, wrap the page with Capacitor (MIT). An iOS build [needs a Mac](https://capacitorjs.com/docs/getting-started/environment-setup), and Apple wants more than [a repackaged website](https://developer.apple.com/app-store/review/guidelines/). | https://developer.mozilla.org/en-US/docs/Games/Techniques/2D_collision_detection | 2026-12-22 |
| engine: 2D browser | Phaser 4.3, a 2D framework used from code, with skills for agents. | Only drawing is needed: PixiJS. A native build is wanted too: Godot. | Free (MIT). Agents tend to write code for version 3, so install its skills first. It is no server: keep the rules outside it. | https://github.com/phaserjs/phaser | 2026-12-22 |
| engine: store-first mobile | Godot 4.7 with GDScript: native Android and iOS builds, exported from a command line. | Ads and purchases carry the business, or Unity assets exist: compare Unity 6.7 LTS. A web card game exists: wrap it. | Free (MIT); its [notice](https://godotengine.org/license/) ships with the game. iOS needs a Mac and an Apple Team ID. The ad plugins come from the community, and [the iOS purchase plugin](https://github.com/godot-sdk-integrations/godot-storekit2/releases) is at 0.2: test both on devices first. | https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html | 2026-12-22 |
| engine: 2D PC | Godot 4.7 with GDScript: its own 2D renderer, physics and tile maps, and scenes as text. | A C# framework with no editor is wanted: MonoGame 3.8. Unity assets exist: Unity 6.7 LTS, free [under $200,000](https://unity.com/products) of revenue and funding in 12 months. | Free (MIT); its [notice](https://godotengine.org/license/) ships with the game. C# rules out web export. Signing a Windows build needs a certificate you supply. | https://docs.godotengine.org/en/stable/tutorials/2d/introduction_to_2d.html | 2026-12-22 |
| engine: 3D browser | Three.js r188: a code library with documentation written for agents. | Physics and a full engine should come built in: Babylon.js 9.40 or PlayCanvas 2.25. | Free (MIT). It only draws: choose physics and structure yourself. Releases remove parts, so pin the version. | https://threejs.org/docs/llms.txt | 2026-12-22 |
| engine: stylised 3D | Godot 4.7 with the Forward+ renderer: scenes as text, and tests and exports from a command line. | The look must be realistic or very dense: Unreal. The browser comes first: Three.js. | Free (MIT); its [notice](https://godotengine.org/license/) ships with the game. PS5 and Xbox Series tools are [due in 2027](https://godotengine.org/article/godot-foundation-receives-donation-of-console-porting-technology-from-w4-games); Switch has none yet. | https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html | 2026-12-22 |
| engine: realistic 3D | Unreal 5.9, with the rules in C++, which is text; Blueprints are not. | It must also run well on phones: Unity 6.7 LTS. The browser is a target: Three.js. The game must outlive version 5: press says version 6 [drops Blueprints and the Actor framework](https://www.gamedeveloper.com/programming/unreal-engine-6-to-remove-blueprints-and-actor-gameplay-framework-from-the-beginning), and nothing read shows that C++ carries over. | Press: [5% royalty](https://www.gamingonlinux.com/2026/12/epic-games-get-more-generous-with-the-new-unreal-engine-5-9-eula/) after a product's first $1 million, 3.5% under its Launch Everywhere with Epic programme. Press: games pay [no seats](https://indietooling.com/posts/unreal-5-9-eula-source), but [another article](https://ai-game.dev/blog/unreal-engine-5-9-eula-changes) leaves open a company above $10 million a year. Epic's licence pages could not be read: the owner reads [the EULA](https://www.unrealengine.com/eula/unrealengine) first. | https://forums.unrealengine.com/t/unreal-engine-5-9-released/2880274 | 2026-12-22 |
| server: online sessions, in a browser | Colyseus 0.18 on Node.js: rooms decided by the server, with prediction, in TypeScript. | The game is installed: next row. Accounts, friends and matchmaking are wanted ready-made: Nakama. One world outgrows one process: see MMO. | Free (MIT). Not yet 1.0, so pin it. A room lives in one process, and more than one process [needs Redis](https://docs.colyseus.io/scalability). Hosting is paid separately. The maker's rough guide is [1,000 to 2,000 connections](https://docs.colyseus.io/faq) for a simple game on a small machine. | https://colyseus.io/blog/colyseus-018-is-here/ | 2026-12-22 |
| server: online sessions, installed game | Godot 4.7, the same project exported as a server without a screen. | It is played in a browser: Colyseus. Ready-made accounts and matchmaking are wanted: add Nakama. | Free (MIT); its [notice](https://godotengine.org/license/) ships with the game. Hosting is paid separately. The maker's [networking sample](https://docs.godotengine.org/en/stable/tutorials/networking/high_level_multiplayer.html) is not written for a dedicated server. | https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_dedicated_servers.html | 2026-12-22 |
| engine and server: MMO | One TypeScript rules core shared by a Three.js client and your own deciding Node.js server, with PostgreSQL. World of ClaudeCraft is a public example to study. | The world splits into rooms: Colyseus. Saving matters more than fast movement: SpacetimeDB 2.19, whose licence allows [one production instance](https://raw.githubusercontent.com/clockworklabs/SpacetimeDB/v2.19.0/LICENSE.txt). | The parts are free. From the example reuse code only (MIT), not its name, art or sound. Its default database set-up is full [near 487 players](https://raw.githubusercontent.com/levy-street/world-of-claudecraft/master/DEPLOY.md); no source shows thousands in one world. | https://raw.githubusercontent.com/levy-street/world-of-claudecraft/master/README.md | 2026-12-22 |
| concept art | OpenAI GPT Image 2.6: pictures made and edited from a command line, with several references. | One character must stay identical across pictures: OpenAI lists that as a limit, so draw or model it. OpenAI cannot be used: [FLUX](https://bfl.ai/legal/terms-of-service), opting out of training on your content. | Paid by use. [The customer owns the output](https://openai.com/policies/services-agreement/), which may not train a competing model. Only in supported countries; the account may need verification. | https://developers.openai.com/api/docs/guides/image-generation | 2026-12-22 |
| mesh | Tripo H3.5 for detail or P2 for few faces, through its command line. | It gets a shape wrong: Meshy, on a paid plan only: it [owns free output](https://www.meshy.ai/terms-of-use) (CC BY 4.0), and may train on your content unless you opt out. TRELLIS.2, run locally, cannot be used as shipped: parts of it are [non-commercial](https://raw.githubusercontent.com/NVlabs/nvdiffrast/main/LICENSE.txt). | Paid account only: Tripo keeps the rights to free output. No training of competing models. Credits are not refunded, and results are [kept 7 days](https://developers.tripo3d.ai/en/blog/asset-retention-policy.md). | https://developers.tripo3d.ai/en/terms | 2026-12-22 |
| rig | Tripo Rig Check, which is free, then Auto Rig: two legs, four, six, eight, birds, snakes and fish. | The model has over 100,000 faces or needs finger bones: [Meshy](https://docs.meshy.ai/en/api/rigging), on a paid plan, for two and four legs only. No account is wanted: [SkinTokens](https://github.com/VAST-AI-Research/SkinTokens) (MIT), on an NVIDIA GPU with 14 GB. | [Same terms](https://developers.tripo3d.ai/en/terms) as mesh. At most 100,000 faces, so reduce the model first. Always name the version: the default is an old one for two legs only. | https://developers.tripo3d.ai/en/docs/animations-rig.md | 2026-12-22 |
| motion | Quaternius Universal Animation Library 1 and 2: 87 free clips on one human skeleton. | The body has four legs: Meshy's library clips, on a paid plan; they may not ship as loose files. A clip for two legs is missing: Meshy's text-to-motion, always with `swift` (BVH, to be converted), because its default `prime` [may not be used](https://docs.meshy.ai/en/api/text-to-motion) in the EU, the UK or South Korea. | CC0: no attribution and no territory limit. Human bodies only. A person downloads the files once. | https://quaternius.itch.io/universal-animation-library | 2026-12-22 |
| sound | ElevenLabs Sound Effects v3, through its command line. | The game is directed at under-18s, a sound runs past 30 seconds or no fee is wanted: Stable Audio 3 Small SFX, run locally, on the licence of the music row: under $1 million a year, affiliates included, and [registered](https://stability.ai/community-license-agreement). A person accepts the terms to get the model. | Paid plan for commercial use, [from $6 a month](https://elevenlabs.io/pricing). Games are allowed; selling the sounds alone is not. Products directed at under-18s need [written approval](https://elevenlabs.io/use-policy); whether files made beforehand count is not said, so ask. Barred in sanctioned countries. Name the v3 model: the default is older. | https://elevenlabs.io/creative-terms | 2026-12-22 |
| music | Stable Audio 3 Medium, run locally; Small-Music where there is no NVIDIA GPU or Apple Silicon. | Revenue is over the limit: ACE-Step 1.5 (MIT), which does not state the rights in its songs and warns that one may infringe by resemblance. There is no local hardware: ElevenLabs Music, while the game is [under $500,000](https://elevenlabs.io/music-terms) in its lifetime and its maker under $1 million a year from all games, affiliates included. Past either, take its Enterprise plan within 60 days, or the music comes out of copies distributed after the 60 days, not of those already sold. | Free under $1 million of yearly revenue, affiliates included; commercial use must be registered. A person accepts the terms to get the model. No page read promises a clean loop. | https://stability.ai/community-license-agreement | 2026-12-22 |
| voice | ElevenLabs Eleven v4: over 90 languages, and voices designed from a description. | The game is directed at under-18s, or no fee or account is wanted: [VoxCPM2](https://github.com/OpenBMB/VoxCPM) (Apache-2.0), local, 30 languages. | Paid plan for commercial use; under-18s and countries as for sound. The terms do not mention games for speech. Name the v4 model: the default is older. A living person's voice needs [explicit consent](https://elevenlabs.io/use-policy). The same text sounds different each time, so keep the files. | https://elevenlabs.io/docs/overview/capabilities/text-to-speech | 2026-12-22 |
| maps: 2D tiles | Tiled 1.12: maps as text, converted from a command line. | The game never leaves its engine: use the engine's own tile maps. For Godot the map needs picture layers: its [converter](https://doc.mapeditor.org/en/stable/manual/export-tscn/) leaves them out. | Free; the editor is [GPL](https://raw.githubusercontent.com/mapeditor/tiled/master/COPYING). On Linux the conversion needs a display or a virtual one. | https://doc.mapeditor.org/en/stable/manual/export/ | 2026-12-22 |
| maps: 3D land, in Godot | Terrain3D 1.1: land built from height files that a script can make. | The engine is Unity or Unreal: use its built-in terrain. The level is small: build it from models. | Free (MIT). Phones and web are experimental. Nothing is said about running without a screen, so prove that first. | https://github.com/TokisanGames/Terrain3D | 2026-12-22 |
| strings | Gettext PO files, checked with Translate Toolkit 3.21 and shown in the engine's false language. | The game is written for the browser: i18next with i18next-cli (MIT). Unity: its own string tables. | Free; the toolkit is [GPL](https://github.com/translate/translate), used to build and not shipped. Its error codes are not documented: fail on any output. | https://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/pofilter_tests.html | 2026-12-22 |
| unit test: web | Vitest 5.1. | The check needs the running game: play driver. | Free (MIT). Needs Node.js 22.12 or later. | https://vitest.dev/guide/ | 2026-12-22 |
| unit test: Godot | GdUnit4 6.2. | Only GDScript is tested and a simpler tool is enough: GUT. | Free (MIT). It lists Godot 4.5 to 4.7.1, not 4.8. Press: it [works on 4.7.2](https://ziva.sh/blogs/godot-gut-gdunit4-simulate-input), but without a screen it refuses to run unless `--ignoreHeadlessMode` is given, and mouse clicks still need a display or a virtual one. | https://github.com/godot-gdunit-labs/gdUnit4 | 2026-12-22 |
| unit test: Unreal | The engine's own Automation Test Framework, run from a command line, with a report as JSON. | A packaged build is tested: Gauntlet. | Part of the engine, under its licence. | https://dev.epicgames.com/documentation/en-us/unreal-engine/run-automation-tests-in-unreal-engine | 2026-12-22 |
| play driver: web | Playwright 1.66, for Godot's web exports too. | The build is not a web page: next two rows. It runs on a phone: see the gaps below. | Free (Apache-2.0). It cannot see inside a canvas: give the game a small read-only view of its state. | https://playwright.dev/docs/intro | 2026-12-22 |
| play driver: Godot, on a desktop | godot-e2e 1.3: plays the project from Python tests. | The game exports to the web: Playwright. An agent wants to explore live: Godot MCP Runtime. | Free (Apache-2.0). A very small project, with no release since July and no word on 4.8. Its launcher runs the project, not the exported build; `connect()` may reach a build started with `--e2e`, which is untested, so try it, or add the separate start check of §2. | https://github.com/RandallLiuXin/godot-e2e | 2026-12-22 |
| play driver: Unreal | Gauntlet, the engine's own runner: starts a packaged build and judges the run. | Control from an outside script is wanted: AltTester, paid, with [a smaller plan](https://alttester.com/alttester-pricing/) on request under EUR 500,000 of yearly revenue. | Part of the engine, under its licence. The steps that play the game must be written. | https://dev.epicgames.com/documentation/en-us/unreal-engine/running-gauntlet-tests-in-unreal-engine | 2026-12-22 |
| visual check: web | Playwright's screenshot comparison. | The picture comes from an installed build: next row. | Free (Apache-2.0). Make and check pictures on the same machine set-up. The first run only writes the reference: look at it before keeping it. | https://playwright.dev/docs/test-snapshots | 2026-12-22 |
| visual check: Godot and Unreal | pixelmatch 8.0, on PNG pictures taken from the build. | An Unreal team approves pictures in the editor: its own Screenshot Comparison Tool. | Free (ISC). Any differing pixel fails, so read the printed count and compare it with your own limit. Take pictures with a display or a virtual one. | https://github.com/mapbox/pixelmatch | 2026-12-22 |
| simulator | Your own seeded script on Node.js that runs the rules core many times and writes a report. | The rules are in GDScript: a Godot script run [without a screen](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html). | Free. It is a pattern to write, not a product to install. | https://nodejs.org/api/worker_threads.html | 2026-12-22 |
| load bots | Your own short bot script on the server's client library (Colyseus has one, MIT): it writes the delays to a file and exits with an error code. The source is a public example. | Only a quick count of connections is wanted: Colyseus's [load test tool](https://docs.colyseus.io/tools/loadtest). It measures no delay, and failed clients [do not change its exit code](https://unpkg.com/@colyseus/loadtest@0.18.4/build/index.mjs). The server is Godot: see the gaps below. | Free to write; the example's code is MIT. Run the bots on another machine: they can fill a processor core before the server does. | https://raw.githubusercontent.com/levy-street/world-of-claudecraft/master/scripts/server_load_jitter.mjs | 2026-12-22 |
| crash reports | Sentry: its own kits for web, Godot and Unreal. | Only Unreal, with many crashes: BugSplat. | Kits free (MIT). [Free plan](https://sentry.io/pricing/): one user and 5,000 errors a month; then from $26 a month, billed yearly. Readable reports need debug symbols uploaded. | https://docs.sentry.io/platforms/godot/ | 2026-12-22 |
| telemetry | PostHog: an agent can query the answers. | Unreal is the main target: GameAnalytics, whose raw data starts [at $499 a month](https://www.gameanalytics.com/pricing). | [Free to 1 million events](https://posthog.com/pricing) a month, kept one year. The Godot kit is beta, and tested on phones only in emulators. | https://posthog.com/docs/libraries/godot | 2026-12-22 |
| release | butler 15.32, to itch.io: one command sends any build. | It sells on Steam: [SteamPipe](https://partner.steamgames.com/doc/sdk/uploading), [$100 a game](https://partner.steamgames.com/doc/gettingstarted/appfee), where a person puts the public build live. Phone stores: [fastlane](https://docs.fastlane.tools/) (MIT), fully supported only on a Mac. | Free (MIT). A browser game may hold [1,000 files and 500 MB](https://itch.io/docs/creators/html5). A new channel is public at once unless `--hidden` is given. | https://itch.io/docs/butler/pushing.html | 2026-12-22 |

**Godot's version.** Pin a new project to 4.7, although 4.8 is the newest stable version, until its
unit test tool, its play driver and every plugin it needs list 4.8, or a trial (§4) proves them on it.
The Godot pages linked above describe 4.8: read the same page for 4.7.

**Gaps on that day.** Three capabilities of §2 have no row, and these parts of the others had no tool or
were not read. Search for them before relying on an answer:

- **Purchases, hosting and CI:** no candidate was compared.
- **Playing an exported Godot build, or any build on a phone:** no proven tool was found. Drive the
  project or the web build, check separately that each exported build starts, and have a person play
  the example on the phone before each release.
- **Bots for a Godot server:** no ready tool was found. Run copies of the game's own client without a
  screen, and prove that on two copies first.
- **Unity:** its unit test, play driver, visual check, crash reports, dedicated server, and tools for
  ads and purchases were not read.
- **Unreal:** its dedicated server, and a simulator for rules in C++, were not read.
- **3D land in a browser game:** no tool was read.
- **Models built from simple shapes:** Blender may suit them, but its pages refused the reader.

## 4. The technology check

**When.** Three times: in the brainstorm, before the first milestone that builds the `slice` tier,
and before release. A project of `prototype` size does it once, in the brainstorm; one that grows
does it again before its architecture document is written. When the prototype is M0 of a larger
game, its technology is a separate choice, made by `references/profiles/game/prototype.md §2`, and
needs no check.

**What.** In the brainstorm, every capability of §2 the game needs in its first scope tier and, for
the engine, what every later tier will need from it, the server first. A need that no row of §2
covers gets the same check, and so does one that a later document finds; its options join the table.
The later checks cover what the game uses and what the next tier adds; before release, read again
the terms and the price of everything in the build and every service it calls. For each capability:

1. Take the candidate of §3 and what its *Leave it when* names as leads. Where that gives one lead or
   none, step 2 looks for another.
2. Search current sources, and read the maker's own page for the version, licence, price, territory
   and age limits. When it cannot be read, say so and mark the fact as press.
3. Keep two or three options and score them on §1. One is enough when the search found no other; the
   table says so.

**What it writes.** One short table, a row for each option: the capability, the option, its score on
the seven points of §1, its sources with the day each was read, its licence and limits, the fallback,
and the recommendation. A fact taken from §3 and not read again names the page §3 links for it and the
day in *Checked*, never the kit.

- During the bootstrap the table waits in the scratch list. The commit that adds the product design
  document carries it in its body, so that a later session finds it.
- It moves into `<project>/docs/design/architecture.md` when that is written, in the third group. The
  choice stands in that document's Decisions section, marked *owner* once accepted, and generation
  makes the ADR from it. At `prototype` size it is three lines of
  `<project>/docs/design/<product>-design.md` instead: the choice with its source and day, its licence
  and limits, the fallback.
- A later check updates the table in the same document. A changed choice is a new ADR that the owner
  accepts and that supersedes the old one.

**The trial.** When two options remain and reading cannot separate them, propose a trial to the
owner. It is a spike (`references/core/lifecycle.md §2`): one question, at most one day for each
option (guess), the same small piece of the game built in each, and the proof §2 names for that
capability. The result goes into the table. The code is deleted.

**New evidence against an accepted choice** is reported as a finding: a row in
`<project>/docs/OPEN-QUESTIONS.md` with the source, its day and what a change would cost, and the
owner to decide. Until then the accepted choice stands. An agent never reopens it silently, and never
swaps a tool while building.

## 5. Licences and the asset register

`<project>/docs/design/asset-register.csv`, made from `assets/templates/game/asset-register.csv`, has
a row for every asset that is generated, bought or taken from a free source, from the first one and
on the day it enters the repository. Placeholders have rows too.

- **`source`** says generated, bought or free, and where a bought or free asset came from. **`tool`**
  is the tool and its version, for a generated one.
- **`terms`** links the licence or terms that applied, and **`terms_date`** is the day they were read.
  Terms change, so read them again at the first asset of each batch.
- **`limits`** names what could stop the game being sold: a revenue threshold, a territory, an age
  limit on players, attribution owed, a plan that must stay paid. Write "none" only after reading the
  terms.
- **`state`** is `placeholder` or `final`. An asset whose limits rule out where, to whom or at what
  income the game will be sold is never `final`: replace it before release.

Read a tool's terms before the first asset is made with it, not after. An account's free plan often
gives other rights than its paid one: record the plan in `notes`. When the terms leave open whether
they cover this game, such as an age limit that may or may not reach files made beforehand, the owner
asks the maker before the asset is `final`.

An asset that owes attribution is named in the game's credits. The notices of the engine and
libraries ship with the game too; their licences stand in the technology table of §4, not in the
register.

A release refuses an asset with no row.
