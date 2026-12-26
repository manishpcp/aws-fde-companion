criteria = phase.get("exit_criteria", [])
if len(criteria) < 2:
    errors.append(f"{name}: needs at least two exit criteria")
for number, item in enumerate(criteria, start=1):
    if not item.get("measure") or not item.get("evidence"):
        errors.append(f"{name} criterion {number}: "
                      "needs a measure and evidence")
