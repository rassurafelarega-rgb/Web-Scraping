'''Expected record contract only; this module does not collect or transform records.'''
from dataclasses import dataclass
from datetime import datetime

@dataclass
class RawListing:
    source_name: str
    source_url: str
    collected_at: datetime
    source_listing_id: str | None = None
    payload: dict | None = None
