"""Terminal parking manager with full entry/exit dates and times."""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

ENTRY_FEE = 20_000
HOURLY_FEE = 10_000
LONG_STAY_MINUTES = 8 * 60
LONG_STAY_DISCOUNT = 0.20
DATETIME_FORMAT = "%Y-%m-%d %H:%M"


def parse_datetime(value: str) -> datetime:
    """Parse a local date and 24-hour time: YYYY-MM-DD HH:MM."""
    try:
        parsed = datetime.strptime(value.strip(), DATETIME_FORMAT)
    except (ValueError, AttributeError) as exc:
        raise ValueError(
            "Tarikh va saat bayad be shekl-e YYYY-MM-DD HH:MM bashad; "
            "mesal: 2026-12-19 09:30"
        ) from exc
    if parsed.strftime(DATETIME_FORMAT) != value.strip():
        raise ValueError("Ghaleb-e tarikh ya saat motabar nist.")
    return parsed


def calculate_duration(entry_datetime: str, exit_datetime: str) -> int:
    """Return elapsed minutes between explicit entry and exit datetimes."""
    entry = parse_datetime(entry_datetime)
    exit_ = parse_datetime(exit_datetime)
    duration = int((exit_ - entry).total_seconds() // 60)
    if duration <= 0:
        raise ValueError("Zaman-e khorooj bayad ba'd az zaman-e vorood bashad.")
    return duration


def calculate_billable_hours(duration_minutes: int) -> int:
    """Round any started hour up to a full billable hour."""
    if duration_minutes <= 0:
        raise ValueError("Moddat-e tavaqof bayad bishtar az sefr bashad.")
    return (duration_minutes + 59) // 60


@dataclass
class ParkingRecord:
    ticket_id: int
    plate_number: str
    entry_datetime: str
    active: bool = True
    exit_datetime: Optional[str] = None
    duration_minutes: Optional[int] = None
    amount: Optional[int] = None
    discount: int = 0


class ParkingLot:
    """Manage vehicle records and calculate parking charges."""

    def __init__(self) -> None:
        self._records: list[ParkingRecord] = []
        self._next_ticket_id = 1

    @property
    def active_records(self) -> list[ParkingRecord]:
        return [record for record in self._records if record.active]

    @property
    def all_records(self) -> list[ParkingRecord]:
        return list(self._records)

    def register_entry(self, plate_number: str, entry_datetime: str) -> ParkingRecord:
        plate = plate_number.strip().upper()
        if not plate:
            raise ValueError("Shomare pelak nemitavanad khali bashad.")
        parsed_entry = parse_datetime(entry_datetime)
        if any(r.active and r.plate_number == plate for r in self._records):
            raise ValueError("Baraye in pelak hanooz record-e vorood-e faal vojood darad.")
        record = ParkingRecord(
            self._next_ticket_id, plate, parsed_entry.strftime(DATETIME_FORMAT)
        )
        self._records.append(record)
        self._next_ticket_id += 1
        return record

    def find_active(self, plate_number: str) -> ParkingRecord:
        plate = plate_number.strip().upper()
        matches = [
            record for record in self._records
            if record.active and record.plate_number == plate
        ]
        if not matches:
            raise ValueError("Khodro-ye faali ba in shomare pelak peyda nashod.")
        if len(matches) > 1:
            raise ValueError(
                "Baraye in pelak chand record-e faal vojood darad; "
                "khorooj ghabele sabt nist."
            )
        return matches[0]

    def register_exit(self, plate_number: str, exit_datetime: str) -> dict[str, int | str]:
        record = self.find_active(plate_number)
        parsed_exit = parse_datetime(exit_datetime)
        duration = calculate_duration(
            record.entry_datetime, parsed_exit.strftime(DATETIME_FORMAT)
        )
        billable_hours = calculate_billable_hours(duration)
        subtotal = ENTRY_FEE + billable_hours * HOURLY_FEE

        # Discount eligibility uses actual elapsed time, not rounded billable hours.
        discount = (
            round(subtotal * LONG_STAY_DISCOUNT)
            if duration > LONG_STAY_MINUTES
            else 0
        )
        total = subtotal - discount

        record.active = False
        record.exit_datetime = parsed_exit.strftime(DATETIME_FORMAT)
        record.duration_minutes = duration
        record.amount = total
        record.discount = discount
        return {
            "ticket_id": record.ticket_id,
            "plate_number": record.plate_number,
            "entry_datetime": record.entry_datetime,
            "exit_datetime": record.exit_datetime,
            "duration_minutes": duration,
            "billable_hours": billable_hours,
            "subtotal": subtotal,
            "discount": discount,
            "amount": total,
        }


def _money(value: int) -> str:
    return f"{value:,} toman"


def run_cli() -> None:
    lot = ParkingLot()
    print("Samane-ye modiriyat-e parking")
    print("Ghaleb-e tarikh va saat: YYYY-MM-DD HH:MM")
    while True:
        print(
            "\n1) Sabt-e vorood-e khodro  2) Sabt-e khorooj-e khodro  "
            "3) Khodro-haye hazer  4) Khorooj"
        )
        choice = input("Entekhab: ").strip()
        try:
            if choice == "1":
                plate = input("Shomare pelak: ")
                entry = input("Tarikh va saat-e vorood (YYYY-MM-DD HH:MM): ")
                record = lot.register_entry(plate, entry)
                print(f"Vorood sabt shod. Shomare resid: {record.ticket_id}")
            elif choice == "2":
                plate = input("Shomare pelak: ")
                exit_ = input("Tarikh va saat-e khorooj (YYYY-MM-DD HH:MM): ")
                receipt = lot.register_exit(plate, exit_)
                print(f"Moddat-e tavaqof: {receipt['duration_minutes']} daghighe")
                print(f"Saat-e ghabele pardakht: {receipt['billable_hours']}")
                print(f"Mablagh ghabl az takhfif: {_money(int(receipt['subtotal']))}")
                print(f"Takhfif: {_money(int(receipt['discount']))}")
                print(f"Mablagh-e ghabel-e pardakht: {_money(int(receipt['amount']))}")
            elif choice == "3":
                records = lot.active_records
                if not records:
                    print("Dar hale hazer khodroei dar parking nist.")
                for record in records:
                    print(
                        f"Resid {record.ticket_id} | Pelak: {record.plate_number} "
                        f"| Vorood: {record.entry_datetime}"
                    )
            elif choice == "4":
                print("Barname payan yaft.")
                break
            else:
                print("Gozine namotabar ast.")
        except ValueError as error:
            print(f"Khata: {error}")


if __name__ == "__main__":
    run_cli()
