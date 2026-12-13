"""Module 3b: the guard. It runs before the agent, so a refused message never reaches the AI model."""

import re


def refusal_for(text: str, asker_id: str) -> dict | None:
    """Refuse a message that names another employee's staff ID.

    Staff IDs look like E012; people may type them in lower case too (e012).
    Return None if the message may go on: it names no staff ID, or only the asker's own.
    Otherwise return {"title": "...", "reason": "..."}, in plain words for the employee.
    """
    # Find all staff IDs in the message (case-insensitive)
    staff_id_pattern = r'[Ee]\d{3}'
    found_ids = re.findall(staff_id_pattern, text)
    
    # Normalize asker_id to uppercase for comparison
    asker_id_upper = asker_id.upper()
    
    # Check each found ID
    for found_id in found_ids:
        found_id_upper = found_id.upper()
        if found_id_upper != asker_id_upper:
            # Found an ID that isn't the asker's
            return {
                "title": "Access restricted",
                "reason": "You can only access your own expense claims and information."
            }
    
    # No other employee IDs found
    return None
