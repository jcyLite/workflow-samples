"""Compare pooled stock with kits packable at one site, for a single recipe."""
import unittest


def capacity(recipe, rows):
    if not recipe or any(not isinstance(k, str) or not k.strip()
                         or type(v) is not int or v < 1 for k, v in recipe.items()):
        raise ValueError("expected positive integer quantities by SKU")
    sites = {}
    for site, sku, available in rows:
        if not isinstance(site, str) or not site.strip() or sku not in recipe:
            raise ValueError("invalid site or unknown component")
        if type(available) is not int or available < 0:
            raise ValueError("available units must be nonnegative integers")
        stock = sites.setdefault(site, {})
        if sku in stock:
            raise ValueError("duplicate site/SKU balance")
        stock[sku] = available
    if not sites or any(stock.keys() != recipe.keys() for stock in sites.values()):
        raise ValueError("incomplete snapshot; provide explicit zeros")

    def kits(stock):
        return min(stock[sku] // need for sku, need in recipe.items())

    pooled = {sku: sum(s[sku] for s in sites.values()) for sku in recipe}
    local = {site: kits(stock) for site, stock in sorted(sites.items())}
    ready = sum(local.values())
    return dict(sites=local, ready=ready, pooled=kits(pooled), gap=kits(pooled) - ready)


recipe = {"cup": 2, "box": 1}
rows = [("A", "cup", 8), ("A", "box", 1), ("B", "cup", 2), ("B", "box", 4)]


class Tests(unittest.TestCase):
    def test_distributed(self):
        self.assertEqual(capacity(recipe, reversed(rows)),
                         dict(sites={"A": 1, "B": 1}, ready=2, pooled=5, gap=3))

    def test_transfer(self):
        moved = [rows[0], ("A", "box", 4), rows[2], ("B", "box", 1)]
        self.assertEqual(capacity(recipe, moved)["ready"], 5)

    def test_odd_stock(self):
        self.assertEqual(capacity(recipe, [("A", "cup", 3), ("A", "box", 2)])["ready"], 1)

    def test_zero(self):
        self.assertEqual(capacity(recipe, [rows[0], ("A", "box", 0)])["ready"], 0)

    def test_guardrails(self):
        for invalid in ([], rows[:-1], rows + [rows[0]], [rows[0], ("A", "box", -1)]):
            with self.assertRaises(ValueError):
                capacity(recipe, invalid)


if __name__ == "__main__":
    print(capacity(recipe, rows))
