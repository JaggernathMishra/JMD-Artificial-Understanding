# 2026-12-17 / cyklus 001
Načteny zdroje 00–03. GitHub metadata private, pull/push true, výchozí main, velikost 0. Předregistrace AU-E0001 commit beee3c34f35e2d5c2a1ad4519127ca5131f91690. Python experiment proveden, viz RESULT.md. Rozhodnutí: nejprve validovat měřicí metody na baseline, nikoli tvrdit porozumění LLM.

# 2026-12-17 / cyklus 002
AU-E0002 předregistrace 66b5f17414ea2b571b53884c1ddc07a7694f6b93. Provedeno v JS, 96 případů, 192 predikcí, první hypotéza 96 chyb, konsenzus 0 chyb při nulovém počátečním pokrytí. Po dotazu 96 odhalených hodnot, žádná nová generalizace. Další krok AU-E0003. Drive nepoužit.

# Cyklus 003
AU-E0003 předregistrace e3bab8a9aa08c2d2f3ccf04f8dc99bdd30c96cb0. JS úplná enumerace 8 pravd, 24 kombinací. Aktivní 16/32, náhodný 26/96 pokrytí, 0 chyb. Zisk 1 vs 0.7849475 bitu. Přímé kopie/negace zvýhodňují aktivní politiku. Další AU-E0004. Drive nepoužit.

# Cyklus 004
AU-E0004 předregistrace b78b1a9c62184d10371ea5f3ea149ffa47884e5d. JS úplná enumerace 48 kombinací, globální pokrytí 0/32, cílové 24/32, uniformní 40/96, bez chyb. Konstruktivní protipříklad, nikoli obecná převaha. Další AU-E0005. Drive nepoužit.

# Cyklus 005
AU-E0005 předregistrace 86c7a8c626106762aa5dfbc1cc80b1bf3b28c84c. JS 384 trajektorií, úzká třída mimo pravdu vykazuje chybný konsenzus bez konfliktu; široká triviálně abstinuje. Po třech důkazech 96/96 vydaných predikcí mimo třídu chybných, 192/288 konfliktů. Kritéria splněna. Další AU-E0006. Drive nepoužit.

# Cyklus 006
Předregistrace c72b75c9e76c5a7a54985c381a4272227174d3c1. JS přesné větvení, průměr konfliktu 3.1111 vs 2.6667, žádné falešné konflikty. Rozšíření 16/32 chybných vážených predikcí u obou. Kritéria splněna; náprava nespolehlivá. Další AU-E0007 reprodukce a šum. Drive nepoužit.

# Cyklus 007
Předregistrace e22a9c0aba37f8f005472761e95bc27e5199afb3. Python 3.13.5 reprodukce časování, šum zvyšuje falešné konflikty. Viz RESULT.md. Další AU-E0008. Drive nepoužit.

# Cyklus 008
Předregistrace cbebbaff26a71112351d85adac0d9eb2a2aca675. JS 256 kombinací podmínek, matched mixture Brier .174932 vs hard .209667; uniform truth uniform .25 vs mixture .311002. Bayes coverage při .9 nulové. Kritéria splněna. Další AU-E0009. Drive nepoužit.

# Cyklus 009
Předregistrace 16a3193290b595b69375550114c7f5902648c063. JS 81 podmínek, matched optimal, witness zvýšení chybných jistých predikcí: {"a":0.25,"b":0.01,"c":0.75,"d":0.01,"brier":0.32686150031317085,"log":0.9296660636040952,"thresholds":[{"t":0.7,"coverage":0.5000000000000001,"wrong":0.25000000000000006,"error":0.5},{"t":0.9,"coverage":0,"wrong":0,"error":null},{"t":0.95,"coverage":0,"wrong":0,"error":null}]}. Další audit E0001/E0007 a přechod k LLM. Drive nepoužit.

# Cyklus 010
AU-A001: skutečné spuštění E0001/E0007, shodné Git hashe a výsledky, oprava nedoloženého původního provedení. E0010 prospektivní protokol, nikoli provedený test. Drive nepoužit.

# Cyklus 014
E0010 user supplied response scored 24/24, baseline 0/24, Brier .0001. Criteria met. Model identity and isolation not independently verified. Next E0011 stronger controls.

# Cyklus 015
E0011 preregistered 8ab059ab53cc5f61926ffb0da389838f145e8597; frozen fixtures verified, baseline 12/24, no LLM response. Null-effect excluded. Await separate chat.

# Cyklus 016
E0011 scored 24/24, baseline 12/24, intervention 12/12 vs 0/12. Source SHA matches. GPT-6.2 self-reported. Next E0012 nonidentifiability and null effects.

# Cykly 017–018
E0012 preregistered 3b39cb0590e1ccfb20a8be8e561c5a3e38af33c1; fixtures frozen and verified. Baselines 8/24 and 16/24. Survivor-count shortcut documented. No model response.

# Cyklus 019
E0012 24/24, all classes 8/8, Brier 0, false certainty 0, API SHA matched. Ceiling effect, survivor-count shortcut, isolation self-reported. Next E0013 equal survivor counts.

# Cyklus 020
E0013 preregistered 65fcbd9a1746eb0f8b1ff2b7419bf714538f772c; frozen fixtures verified. Equal survivor counts, baseline 8/24 count-only, 16/24 first, oracle 24/24. Await model.

# Cyklus 021
E0013 24/24, all classes 8/8, Brier 0, false certainty 0, API SHA matched. Ceiling effect across four pilots; move to harder hypothesis discovery and query selection. Isolation self-reported.

# Cyklus 022
E0014 preregistered 52e16a94ca91790c3ab7952a877efe3d957f6af9; generated and verified fixtures. 256 hypotheses, 24 worlds, query baselines 3/12 first and 4/12 expected random. Await isolated model. Independent oracle cross-check pending.

# Cyklus 023
E0014 set 23/24, query 24/24, ambiguous both 12/12, H04 wrong at 99%, Brier .0411958333/.000175. Second enumeration agrees with frozen key. API SHA matched. Next controlled verification experiment. Isolation self-reported.

# Cyklus 024
E0015 preregistered 7ab635369961479c3022bcb6ae531d1f2f9fdb00; fixtures frozen and verified, independent coefficient enumeration 24/24. Await A/B responses.