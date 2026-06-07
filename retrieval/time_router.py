import re


def detect_time_query(question):

    question = question.lower()

    patterns = [
        r"(\d+)\s*hour",
        r"(\d+)\s*hours",
        r"(\d+):(\d+):(\d+)",
        r"(\d+):(\d+)"
    ]

    for pattern in patterns:

        match = re.search(pattern, question)

        if match:

            # 3 hour
            if "hour" in pattern:

                hour = int(match.group(1))

                if "start" in question:
                    return (hour - 1) * 3600

                elif "middle" in question:
                    return (hour - 1) * 3600 + 1800

                elif "end" in question:
                    return hour * 3600 - 1

                else:
                    return (hour - 1) * 3600

            # hh:mm:ss
            if len(match.groups()) == 3:

                h = int(match.group(1))
                m = int(match.group(2))
                s = int(match.group(3))

                return h * 3600 + m * 60 + s

            # mm:ss
            if len(match.groups()) == 2:

                m = int(match.group(1))
                s = int(match.group(2))

                return m * 60 + s

    return None