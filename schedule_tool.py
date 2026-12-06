import re


def parse_time_to_minutes(line: str):
    # صيغة 24 ساعة مثل 9:30 أو 14:00
    m24 = re.search(r"\b(\d{1,2}):(\d{2})\b", line)
    if m24:
        hour = int(m24.group(1))
        minute = int(m24.group(2))
        if not (0 <= hour <= 23 and 0 <= minute <= 59):
            return None
        return hour * 60 + minute

    # صيغة 12 ساعة مثل 2pm أو 10 am
    m12 = re.search(r"\b(\d{1,2})\s*(am|pm)\b", line, re.IGNORECASE)
    if m12:
        hour = int(m12.group(1))
        if not (1 <= hour <= 12):
            return None
        meridiem = m12.group(2).lower()
        if meridiem == "pm" and hour != 12:
            hour += 12
        if meridiem == "am" and hour == 12:
            hour = 0
        return hour * 60

    return None


def build_schedule(raw_text: str):
    scheduled = []
    unscheduled = []

    for raw_line in raw_text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        mins = parse_time_to_minutes(line)
        if mins is not None:
            scheduled.append((mins, line))
        else:
            unscheduled.append(line)

    scheduled.sort(key=lambda x: x[0])
    return scheduled, unscheduled


if __name__ == "__main__":
    sample = """
    مراجعة الكود الساعة 16:30
    اجتماع الفريق 9:00
    تجهيز عرض التسليم بدون وقت محدد
    مكالمة العميل 2pm
    """
    sched, unsched = build_schedule(sample)
    print("المرتب حسب الوقت:")
    for _, item in sched:
        print("-", item)
    print("\nبدون وقت محدد:")
    for item in unsched:
        print("-", item)
