# Adoption from the URL alone (Mike commissioned, 2026-12-02)

His words, recorded verbatim:

> I would like the atelier doctrine to be easy to adopt by someone else using
> claude code. I am thinking as simple as they should be able to take a normal
> claude code session that is nothing to do with me (its not me, my computer,
> my accounts etc) and they give it the URL to the public repo. From there it
> will ask their permission to install the relevant tools, skills etc and from
> then on be used in their own claude code sessions

The test is a stranger's ordinary Claude Code session, given only
`https://github.com/mike548141/atelier`. Today that session would read a README
written to one principal, find two install commands for the plugin, and miss
the rest: the instruments (`instruments/install`), the pre-commit hook, the
instance profile, the user-level onramp and the session-open prompt are each
reached by a different route, and some assume the author's machine.

Related, not the same: `260/010` (one real peer adoption, which this makes
cheap to try) and `260/020` (the practice/instance split, which a stranger's
install will exercise).
