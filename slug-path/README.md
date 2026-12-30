# The old URL reaches a page. Is it the right one?

A merchant renames a product twice. The approved destination for `/cup` is now `/shop/mug`. A homepage redirect would reach a published page and still lose the product.

Run `python3 check.py` with Python 3.9 or later. Seven synthetic cases show a direct route, a longer chain, a live but incorrect destination, a missing destination, a loop, conflicting rules and a repeated identical row.

The exercise uses three independent inputs. The migration plan says which destination is correct. The redirect rows describe how to get there. A list of published paths tells us whether the final target exists. A chain that reaches the right page is flagged separately for possible simplification.

Assume exact same-site paths with consistent slash conventions. Regex rules, query parameters, HTTP codes, rule order and external destinations are outside the example. Conflicting rows require review. The script makes no requests and changes no redirects. It is independent of any plugin or export schema. Created with Codex assistance.
