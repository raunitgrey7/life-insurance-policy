import re

def parse_query(query: str):
    age_match = re.search(r'(\d+)[- ]*year[- ]*old', query)
    age = int(age_match.group(1)) if age_match else None

    gender = 'male' if 'male' in query.lower() or 'm' in query.lower() else 'female'

    surgery_match = re.search(r'(knee surgery|hip replacement|.*surgery)', query.lower())
    procedure = surgery_match.group(1) if surgery_match else "unknown"

    location_match = re.search(r'in (\w+)', query.lower())
    location = location_match.group(1) if location_match else "unknown"

    policy_match = re.search(r'(\d+)[ -]*month[- ]*old', query.lower())
    policy_duration_months = int(policy_match.group(1)) if policy_match else None

    return {
        "age": age,
        "gender": gender,
        "procedure": procedure,
        "location": location,
        "policy_duration_months": policy_duration_months
    }
