"""가상 에이전트 실습용 목록/CSV 내보내기 starter.

CSV 내보내기의 페이지 한정 결함은 실습을 위해 의도적으로 남겨 둔 것이다.
"""

from __future__ import annotations

import csv
import io
from collections.abc import Iterable, Mapping

PAGE_SIZE = 2
VALID_FILTERS = ("전체", "완료", "진행")

# ID 순서로 고정된 실습용 fixture
ITEMS: tuple[dict[str, str], ...] = (
    {"ID": "A01", "상태": "완료"},
    {"ID": "A02", "상태": "진행"},
    {"ID": "A03", "상태": "완료"},
    {"ID": "A04", "상태": "완료"},
    {"ID": "A05", "상태": "진행"},
    {"ID": "A06", "상태": "완료"},
)


def get_page_rows(status_filter: str = "전체", page: int = 1) -> list[dict[str, str]]:
    """필터에 맞는 목록을 ID 순서대로 유지하며 page번째 2건을 반환한다.

    status_filter는 '전체', '완료', '진행' 중 하나이고 page는 1부터 시작한다.
    """
    if status_filter not in VALID_FILTERS:
        raise ValueError(f"지원하지 않는 필터: {status_filter!r}")
    if isinstance(page, bool) or not isinstance(page, int) or page < 1:
        raise ValueError("page는 1 이상의 정수여야 합니다.")

    matched = (
        ITEMS
        if status_filter == "전체"
        else tuple(item for item in ITEMS if item["상태"] == status_filter)
    )
    start = (page - 1) * PAGE_SIZE
    return [dict(item) for item in matched[start : start + PAGE_SIZE]]


def export_csv(page_rows: Iterable[Mapping[str, str]]) -> str:
    """전달받은 page_rows만 헤더 ID,상태와 함께 CSV 문자열로 반환한다."""
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["ID", "상태"])
    for row in page_rows:
        writer.writerow([row["ID"], row["상태"]])
    return output.getvalue()
