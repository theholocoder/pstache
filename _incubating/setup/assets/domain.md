# Domain docs

How skills use this repo's domain documentation.

## Before exploring, read these

- `GLOSSARY.md` at the root, or `GLOSSARY-MAP.md` if it exists: it points at one `GLOSSARY.md` per context. Read the ones relevant to the topic.
- `docs/adr/`: the ADRs that touch the area you are about to change. In a multi-context repo, also `src/<context>/docs/adr/`.

If a file doesn't exist, go on silently. Don't suggest creating it. The `domain-modeling` skill creates them when a term or a decision is settled.

## Layout

```
/
├── GLOSSARY.md
├── docs/adr/
│   ├── 0001-event-sourced-orders.md
│   └── 0002-postgres-for-write-model.md
└── src/
```

## Use the glossary's words

When your output names a domain concept (an issue title, a test name, a proposal), use the glossary's term. Don't drift to synonyms it rules out. A concept missing from the glossary means you are inventing language, or there is a real gap: note it for `domain-modeling`.

## Flag ADR conflicts

If your output contradicts an ADR, say so instead of silently overriding it:

> Contradicts ADR-0007 (event-sourced orders), but worth reopening because...
