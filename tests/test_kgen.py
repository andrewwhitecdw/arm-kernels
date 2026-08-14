import unittest
from types import SimpleNamespace

from kgen import generate_block


class TestKgen(unittest.TestCase):
    def test_empty_operand_does_not_crash(self):
        blk = SimpleNamespace(
            isa="SCALAR",
            typebits=32,
            laneops=1,
            count=1,
            opcode="nop",
            operand=["%s", "['']"],
        )
        lines = []
        clobber = set()
        block_ops = []
        generate_block(lines, clobber, block_ops, blk)
        self.assertEqual(len(lines), 1)
        self.assertEqual(lines[0], '        "nop  \\n\\t"')
