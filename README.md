# keeganricerealtor.com

Static site for Keegan Rice, REALTOR® (Badger Peabody & Smith Realty).

- Build: `python3 build.py` → `dist/` (Cloudflare Pages: build command `python3 build.py`, output `dist`)
- Blog posts: one JSON file per post in `posts/` (`slug`, `date`, `date_h`, `title`, `desc`, `img`, `towns`, `search_label`, `html`, `faq`). Posts dated in the future are skipped until that date's build.
- All search/contact links route to krice.badgerpeabodysmith.com (DeltaNET).
- Content rule: no invented facts, stats or quotes. Cite sources for any figures.
