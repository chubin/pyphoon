import calendar
import io
import time
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import pyphoon


def timestamp_for(date):
    with patch("sys.argv", ["pyphoon", date]), patch(
        "pyphoon.putmoon", return_value=""
    ) as putmoon, redirect_stdout(io.StringIO()):
        pyphoon.main()
    return putmoon.call_args[0][0]


class DateArgumentTests(unittest.TestCase):
    def test_equivalent_offsets_identify_the_same_instant(self):
        expected = calendar.timegm((2023, 8, 1, 18, 31, 34))
        for date in (
            "2023-08-01T18:31:34Z",
            "2023-08-01T14:31:34-04:00",
            "2023-08-02T00:01:34+05:30",
        ):
            with self.subTest(date=date):
                self.assertEqual(timestamp_for(date), expected)

    def test_date_without_offset_remains_local(self):
        expected = time.mktime((2023, 8, 1, 18, 31, 34, 0, 0, -1))
        self.assertEqual(timestamp_for("2023-08-01 18:31:34"), expected)
