import sys

from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestRecursionLimit(TransactionCase):
    def test_recursion_limit_is_raised(self):
        """Loading the module raises the Python recursion limit (default 1000)."""
        self.assertGreaterEqual(sys.getrecursionlimit(), 10000)
