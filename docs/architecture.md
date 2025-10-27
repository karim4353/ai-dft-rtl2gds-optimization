# Architecture

Flow diagram (textual):

RTL -> ATPG (emulated) -> pattern set -> feature extraction (toggle proxy, path proxies) -> ML pruner -> pruned+re-ranked patterns -> simulated coverage & signature generation -> diagnoser training/inference -> coarse localization mapping to modules/layout regions.

TODO: add vendor integration hooks (TCL examples in `integration/`).
