"""SEO phase 2 (2026-12-14): expansions of the pages closest to Google page 1.
Each module defines apply(GLC, TOPICS) and mutates the glossary dicts (glossary_content) or the
credit-topic dicts (credit_topics_content_en/es/pt) in place before the pages are built."""
import importlib, pkgutil


def apply_all(GLC, TOPICS):
    for m in sorted(pkgutil.iter_modules(__path__), key=lambda m: m.name):
        importlib.import_module(f"{__name__}.{m.name}").apply(GLC, TOPICS)
