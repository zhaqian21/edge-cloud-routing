"""Domains, panels and model pairs for the published evaluation."""

DOMAINS = ("hotpot", "twowiki", "triviaqa", "drop", "musique")
BATCHES = ("main", "added")
QWEN_FLASH = "qwen-flash"
QWEN_LONGCAT = "qwen-longcat"
MINI_FLASH = "minicpm-flash"
MINI_LONGCAT = "minicpm-longcat"
MODEL_PAIRS = (QWEN_FLASH, QWEN_LONGCAT, MINI_FLASH, MINI_LONGCAT)
