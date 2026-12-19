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
        raise ValueError("تاریخ و ساعت باید به شکل YYYY-MM-DD HH:MM باشد؛ نمونه: 2026-12-19 09:30") from exc
    if parsed.strftime(DATETIME_FORMAT) != value.strip():
        raise ValueError("قالب تاریخ یا ساعت معتبر نیست.")
    return parsed


def calculate_duration(entry_datetime: str, exit_datetime: str) -> int:
    """Return elapsed minutes between explicit entry and exit datetimes."""
    entry = parse_datetime(entry_datetime)
    exit_ = parse_datetime(exit_datetime)
    duration = int((exit_ - entry).total_seconds() // 60)
    if duration <= 0:
        raise ValueError("زمان خروج باید بعد از زمان ورود باشد.")
    return duration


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
            raise ValueError("شماره پلاک نمی‌تواند خالی باشد.")
        parsed_entry = parse_datetime(entry_datetime)
        if any(r.active and r.plate_number == plate for r in self._records):
            raise ValueError("برای این پلاک هنوز رکورد ورود فعال وجود دارد.")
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
            raise ValueError("خودروی فعالی با این شماره پلاک پیدا نشد.")
        if len(matches) > 1:
            raise ValueError("برای این پلاک چند رکورد فعال وجود دارد؛ خروج قابل ثبت نیست.")
        return matches[0]

    def register_exit(self, plate_number: str, exit_datetime: str) -> dict[str, int | str]:
        record = self.find_active(plate_number)
        parsed_exit = parse_datetime(exit_datetime)
        duration = calculate_duration(record.entry_datetime, parsed_exit.strftime(DATETIME_FORMAT))
        full_hours = duration // 60
        subtotal = ENTRY_FEE + full_hours * HOURLY_FEE
        # The discount applies only when the stay is strictly longer than 8 hours.
        discount = round(subtotal * LONG_STAY_DISCOUNT) if duration > LONG_STAY_MINUTES else 0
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
            "full_hours": full_hours,
            "subtotal": subtotal,
            "discount": discount,
            "amount": total,
        }


def _money(value: int) -> str:
    return f"{value:,} تومان"


def run_cli() -> None:
    lot = ParkingLot()
    print("سامانهٔ مدیریت پارکینگ")
    print("قالب تاریخ و ساعت: YYYY-MM-DD HH:MM")
    while True:
        print("\n1) ثبت ورود خودرو  2) ثبت خروج خودرو  3) خودروهای حاضر  4) خروج")
        choice = input("انتخاب: ").strip()
        try:
            if choice == "1":
                plate = input("شماره پلاک: ")
                entry = input("تاریخ و ساعت ورود (YYYY-MM-DD HH:MM): ")
                record = lot.register_entry(plate, entry)
                print(f"ورود ثبت شد. شمارهٔ رسید: {record.ticket_id}")
            elif choice == "2":
                plate = input("شماره پلاک: ")
                exit_ = input("تاریخ و ساعت خروج (YYYY-MM-DD HH:MM): ")
                receipt = lot.register_exit(plate, exit_)
                print(f"مدت توقف: {receipt['duration_minutes']} دقیقه")
                print(f"مبلغ قبل از تخفیف: {_money(int(receipt['subtotal']))}")
                print(f"تخفیف: {_money(int(receipt['discount']))}")
                print(f"مبلغ قابل پرداخت: {_money(int(receipt['amount']))}")
            elif choice == "3":
                records = lot.active_records
                if not records:
                    print("در حال حاضر خودرویی در پارکینگ نیست.")
                for record in records:
                    print(
                        f"رسید {record.ticket_id} | پلاک: {record.plate_number} "
                        f"| ورود: {record.entry_datetime}"
                    )
            elif choice == "4":
                print("برنامه پایان یافت.")
                break
            else:
                print("گزینه نامعتبر است.")
        except ValueError as error:
            print(f"خطا: {error}")


if __name__ == "__main__":
    run_cli()
