"""Quickstart: list records from a connected Survey Sparrow account.

Run with DESKLINE_API_KEY set and an end user ID:
    python examples/quickstart.py cons_...
"""

import sys

from deskline_survey_sparrow import DesklineSurveySparrowClient


def main() -> None:
    client = DesklineSurveySparrowClient()
    api = client.for_consumer(sys.argv[1])
    for record in api.iterate_records(limit=50):
        print(record["id"])


if __name__ == "__main__":
    main()
