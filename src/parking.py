"""Terminal parking-lot manager for the software engineering lab.

The program is an educational example and keeps active records in memory only.
"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

ENTRY_FEE = 10_000
HOURLY_FEE = 20_000
LONG_STAY_MINUTES = 8 * 60
LONG_STAY_DISCOUNT = 0.20
TIME_FORMAT = "%H:%M"


def parse_time(value: str) -> int:
    """Convert a 24-hour HH:MM value to minutes after midnight."""
    try:
        parsed = datetime.strptime(value.strip(), TIME_FORMAT)
    except (ValueError, AttributeError) as exc:
        raise ValueError("ساعت باید با قالب ۲۴ ساعته و به شکل HH:MM باشد.") from exc
    if parsed.strftime(TIME_FORMAT) != value.strip():
        raise ValueError("قالب ساعت معتبر نیست؛ نمونهٔ درست: 09:30")
    return parsed.hour * 60 + parsed.minute


def calculate_duration(entry_time: str, exit_time: str) -> int:
    """Return duration in minutes; an earlier exit clock means next day."""
    entry = parse_time(entry_time)
    exit_ = parse_time(exit_time)
    if exit_ < entry:
        exit_ += 24 * 60
    return exit_ - entry


@dataclass
class ParkingRecord:
    ticket_id: int
    vehicle_name: str
    entry_time: str
    active: bool = True
    exit_time: Optional[str] = None
    duration_minutes: Optional[int] = None
    amount: Optional[int] = None
    discount: int = 0


class ParkingLot:
    """Manage vehicle entries, exits, and fees for one parking lot."""

    def __init__(self) -> None:
        self._records: list[ParkingRecord] = []
        self._next_ticket_id = 1

    @property
    def active_records(self) -> list[ParkingRecord]:
        return [record for record in self._records if record.active]

    @property
    def all_records(self) -> list[ParkingRecord]:
        return list(self._records)

    def register_entry(self, vehicle_name: str, entry_time: str) -> ParkingRecord:
        name = vehicle_name.strip()
        if not name:
            raise ValueError("نام یا مدل خودرو نمی‌تواند خالی باشد.")
        parse_time(entry_time)
        record = ParkingRecord(self._next_ticket_id, name, entry_time.strip())
        self._records.append(record)
        self._next_ticket_id += 1
        return record

    def find_active(self, vehicle_name: str, entry_time: str) -> ParkingRecord:
        name = vehicle_name.strip()
        parse_time(entry_time)
        matches = [
            record for record in self._records
            if record.active
            and record.vehicle_name.casefold() == name.casefold()
            and record.entry_time == entry_time.strip()
        ]
        if not matches:
            raise ValueError("خودروی فعالی با این نام و ساعت ورود پیدا نشد.")
        if len(matches) > 1:
            raise ValueError("چند رکورد یکسان وجود دارد؛ برای جلوگیری از ثبت خروج اشتباه، مشخصات را دقیق‌تر کنید.")
        return matches[0]

    def register_exit(self, vehicle_name: str, entry_time: str, exit_time: str) -> dict[str, int | str]:
        record = self.find_active(vehicle_name, entry_time)
        duration = calculate_duration(record.entry_time, exit_time)
        full_hours = duration // 60
        subtotal = ENTRY_FEE + full_hours * HOURLY_FEE
        discount = round(subtotal * LONG_STAY_DISCOUNT) if duration >= LONG_STAY_MINUTES else 0
        total = subtotal - discount
        record.active = False
        record.exit_time = exit_time.strip()
        record.duration_minutes = duration
        record.amount = total
        record.discount = discount
        return {
            "ticket_id": record.ticket_id,
            "vehicle_name": record.vehicle_name,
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
    while True:
        print("\n1) ثبت ورود خودرو  2) ثبت خروج خودرو  3) خودروهای حاضر  4) خروج")
        choice = input("انتخاب: ").strip()
        try:
            if choice == "1":
                name = input("نام/مدل خودرو: ")
                time = input("ساعت ورود (HH:MM): ")
                record = lot.register_entry(name, time)
                print(f"ورود ثبت شد. شمارهٔ رسید: {record.ticket_id}")
            elif choice == "2":
                name = input("نام/مدل خودرو: ")
                entry = input("ساعت ورود ثبت‌شده (HH:MM): ")
                exit_ = input("ساعت خروج (HH:MM): ")
                receipt = lot.register_exit(name, entry, exit_)
                print(f"مدت توقف: {receipt['duration_minutes']} دقیقه")
                print(f"تخفیف: {_money(int(receipt['discount']))}")
                print(f"مبلغ قابل پرداخت: {_money(int(receipt['amount']))}")
            elif choice == "3":
                records = lot.active_records
                if not records:
                    print("در حال حاضر خودرویی در پارکینگ نیست.")
                for record in records:
                    print(f"رسید {record.ticket_id} | {record.vehicle_name} | ورود: {record.entry_time}")
            elif choice == "4":
                print("برنامه پایان یافت.")
                break
            else:
                print("گزینه نامعتبر است.")
        except ValueError as error:
            print(f"خطا: {error}")


if __name__ == "__main__":
    run_cli()
