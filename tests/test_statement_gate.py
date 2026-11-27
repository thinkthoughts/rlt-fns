import unittest
from scripts.statement_gate import validate_rows, compare

class GateTests(unittest.TestCase):
    def setUp(self):
        self.expected = {"RLT.FNS.t":"theorem"}
        self.row = {"name":"RLT.FNS.t","kind":"theorem","type_expr":"P",
                    "type_pp":"P","value_expr":"","axioms":["propext"]}
    def test_valid(self):
        self.assertEqual(len(validate_rows([self.row],self.expected)),1)
    def test_forbidden_axiom(self):
        with self.assertRaises(ValueError):
            validate_rows([dict(self.row,axioms=["sorryAx"])],self.expected)
    def test_missing(self):
        with self.assertRaises(ValueError):
            validate_rows([],self.expected)
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            validate_rows([self.row,self.row],self.expected)
    def test_unknown(self):
        with self.assertRaises(ValueError):
            validate_rows([dict(self.row,name="RLT.FNS.extra")],self.expected)
    def test_wrong_kind(self):
        with self.assertRaises(ValueError):
            validate_rows([dict(self.row,kind="axiom")],self.expected)
    def test_altered_type(self):
        a=validate_rows([self.row],self.expected)
        b=validate_rows([dict(self.row,type_expr="Q")],self.expected)
        with self.assertRaises(ValueError):
            compare(a,b)
    def test_altered_display(self):
        a=validate_rows([self.row],self.expected)
        b=validate_rows([dict(self.row,type_pp="Q")],self.expected)
        with self.assertRaises(ValueError):
            compare(a,b)
    def test_definition_body(self):
        e={"RLT.FNS.t":"def"}
        a=validate_rows([dict(self.row,kind="def",value_expr="x")],e)
        b=validate_rows([dict(self.row,kind="def",value_expr="y")],e)
        with self.assertRaises(ValueError):
            compare(a,b)
