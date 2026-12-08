import unittest
from datetime import date
from app import calculate, app

class NoticeTests(unittest.TestCase):
    def test_boundaries(self):
        expiry = date(2027, 6, 30)
        for day, expected in [('2027-03-31','Upcoming'), ('2027-04-01','Open'), ('2027-05-31','Open'), ('2027-06-01','Missed')]:
            with self.subTest(day=day):
                self.assertEqual(calculate(expiry,30,90,date.fromisoformat(day))['status'], expected)
    def test_leap_year(self):
        self.assertEqual(calculate(date(2024,3,1),1,1,date(2024,2,29))['closes'],date(2024,2,29))
    def test_invalid(self):
        for low, high in [(90,30),(-1,30),(0,3651)]:
            with self.assertRaises(ValueError):
                calculate(date.today(),low,high,date.today())
    def test_web(self):
        client=app.test_client()
        self.assertEqual(client.get('/').status_code,200)
        response=client.post('/',data={'expiry':'2027-06-30','as_of':'2027-05-01','minimum':'30','maximum':'90','clause':'<script>alert(1)</script>'})
        self.assertIn(b'2027-05-31',response.data)
        self.assertNotIn(b'<script>alert(1)</script>',response.data)
        self.assertIn(b'role="alert"',client.post('/',data={}).data)

if __name__ == '__main__': unittest.main()
