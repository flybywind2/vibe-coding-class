"""현재 구현에서 통과하는 기준 테스트."""

import csv
import io
import unittest

from export import export_csv, get_page_rows


class ExportBaselineTest(unittest.TestCase):
    def test_in_progress_first_page_ids_order_and_header(self):
        rows = get_page_rows("진행", 1)
        exported = export_csv(rows)

        self.assertEqual(exported.splitlines()[0], "ID,상태")
        self.assertEqual([row["ID"] for row in rows], ["A02", "A05"])
        parsed = list(csv.reader(io.StringIO(exported)))
        self.assertEqual(parsed[0], ["ID", "상태"])
        self.assertEqual(parsed[1:], [["A02", "진행"], ["A05", "진행"]])


if __name__ == "__main__":
    unittest.main()
