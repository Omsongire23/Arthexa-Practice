import unittest
from algorithms import withdraw, second_largest
from bill_splitter import share_per_person, total_with_tip
from models import cricket_run_rate, ticket_summary
from duplicates import has_duplicates_fast, has_duplicates_slow
from marks_report import grade
from buggy import average_marks


class Day2Tests(unittest.TestCase):
    def test_bill_examples(self):
        for bill, tip, people, expected in [(1200,10,4,330),(500,0,2,250),(300,20,3,120),(0,0,1,0),(100,20,1,120)]:
            with self.subTest(bill=bill, tip=tip, people=people):
                self.assertAlmostEqual(share_per_person(bill, tip, people), expected)

    def test_bad_inputs(self):
        cases = [(1200,10,0),(1200,10,-2),(1200,10,2.5),(-1,0,2),(10,500,1),(10,-1,1),("abc",0,1),("",0,1),(float("nan"),0,1),(float("inf"),0,1)]
        for scenario in cases:
            with self.subTest(scenario=scenario):
                with self.assertRaises(ValueError):
                    share_per_person(*scenario)

    def test_atm(self):
        self.assertEqual(withdraw(5000,"1234","1234",2000),3000)

    def test_atm_errors(self):
        for case in [(5000,"1111","1234",2000),(1000,"1234","1234",2000),(5000,"1234","1234",150)]:
            with self.subTest(case=case):
                with self.assertRaises(ValueError):
                    withdraw(*case)

    def test_second(self):
        self.assertEqual(second_largest([7,3,9,5,9]),7)
        self.assertEqual(second_largest([-5,-2,-3]),-3)

    def test_second_error(self):
        with self.assertRaises(ValueError): second_largest([7,7])

    def test_duplicates(self):
        for values, expected in [([1,2,3,2],True),([1,2,3],False),([],False)]:
            self.assertEqual(has_duplicates_fast(values),expected)
            self.assertEqual(has_duplicates_slow(values),expected)

    def test_grades(self):
        self.assertEqual([grade(x) for x in (90,75,50,49)],["A","B","C","F"])

    def test_cricket(self):
        self.assertAlmostEqual(cricket_run_rate(75,"12.3"),6)

    def test_ticket(self):
        self.assertIn("Nashik to Mumbai",ticket_summary({"passenger":"Om","from":"Nashik","to":"Mumbai","date":"2027-01-05","seat":14}))

    def test_average(self):
        self.assertEqual(average_marks([80,70,90]),80)

    def test_empty_average(self):
        with self.assertRaises(ValueError): average_marks([])


if __name__ == "__main__":
    unittest.main()
